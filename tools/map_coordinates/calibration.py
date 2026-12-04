"""Calibrate a fixed tacmap view using measured screen and Auroa grid points."""

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path


@dataclass(frozen=True)
class Point:
    x: float
    y: float

    def __post_init__(self):
        if not (math.isfinite(self.x) and math.isfinite(self.y)):
            raise ValueError("Coordinates must be finite")

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def cross(self, other):
        return self.x * other.y - self.y * other.x


@dataclass(frozen=True)
class Control:
    screen: Point
    grid: Point


@dataclass(frozen=True)
class Calibration:
    origin: Control
    screen_a: Point
    screen_b: Point
    grid_a: Point
    grid_b: Point

    @classmethod
    def from_controls(cls, origin, a, b):
        screen_a, screen_b = a.screen - origin.screen, b.screen - origin.screen
        grid_a, grid_b = a.grid - origin.grid, b.grid - origin.grid
        for label, first, second in (
            ("Screen", screen_a, screen_b),
            ("Grid", grid_a, grid_b),
        ):
            scale = math.hypot(first.x, first.y) * math.hypot(second.x, second.y)
            if not math.isfinite(scale) or abs(first.cross(second)) <= scale * 1e-6:
                raise ValueError(f"{label} controls must form a nondegenerate triangle")
        return cls(origin, screen_a, screen_b, grid_a, grid_b)

    def grid_at(self, screen):
        offset = screen - self.origin.screen
        determinant = self.screen_a.cross(self.screen_b)
        a = offset.cross(self.screen_b) / determinant
        b = self.screen_a.cross(offset) / determinant
        return Point(
            self.origin.grid.x + a * self.grid_a.x + b * self.grid_b.x,
            self.origin.grid.y + a * self.grid_a.y + b * self.grid_b.y,
        )

    def affine(self):
        det = self.screen_a.cross(self.screen_b)
        x_a, x_b = self.screen_b.y / det, -self.screen_a.y / det
        y_a, y_b = -self.screen_b.x / det, self.screen_a.x / det
        easting_x = x_a * self.grid_a.x + x_b * self.grid_b.x
        easting_y = y_a * self.grid_a.x + y_b * self.grid_b.x
        northing_x = x_a * self.grid_a.y + x_b * self.grid_b.y
        northing_y = y_a * self.grid_a.y + y_b * self.grid_b.y
        x, y = self.origin.screen.x, self.origin.screen.y
        coefficients = (
            easting_x, easting_y, self.origin.grid.x - easting_x * x - easting_y * y,
            northing_x, northing_y, self.origin.grid.y - northing_x * x - northing_y * y,
        )
        if not all(map(math.isfinite, coefficients)):
            raise ValueError("Invalid affine transform")
        return coefficients


def read_control(row):
    return Control(Point(*row["screen"]), Point(*row["grid"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calibration", type=Path)
    parser.add_argument("x", nargs="?", type=float, help="Horizontal pixel in the calibrated view")
    parser.add_argument("y", nargs="?", type=float, help="Vertical pixel in the calibrated view")
    parser.add_argument("--overlay-config", type=Path, metavar="FINGERPRINT",
                        help="Emit the calibrated overlay profile using a map fingerprint")
    args = parser.parse_args()
    if args.overlay_config:
        if args.x is not None or args.y is not None:
            parser.error("--overlay-config cannot be combined with pixel coordinates")
    elif args.x is None or args.y is None:
        parser.error("Provide both pixel coordinates or --overlay-config")
    try:
        data = json.loads(args.calibration.read_text(encoding="utf-8"))
        controls = tuple(read_control(row) for row in data["fit"])
        calibration = Calibration.from_controls(*controls)
        check = read_control(data["check"])
        residual = calibration.grid_at(check.screen) - check.grid
        error = math.hypot(residual.x, residual.y)
        limit = data["max_error_m"]
        if not math.isfinite(limit) or limit <= 0:
            raise ValueError("max_error_m must be positive and finite")
        if check.screen in (row.screen for row in controls):
            raise ValueError("The check point must be separate from the fit points")
        if error > limit:
            raise ValueError(f"Independent check missed by {error:.1f} m (limit {limit:.1f} m)")
        if args.overlay_config:
            fingerprint = json.loads(args.overlay_config.read_text(encoding="utf-8-sig"))
            x, y, width, height = fingerprint["map"]
            if any(not (x <= c.screen.x < x + width and y <= c.screen.y < y + height)
                   for c in (*controls, check)):
                raise ValueError("All calibration controls must be within the fingerprinted map rectangle")
            result = {**fingerprint, "transform": calibration.affine(), "check_error_m": error}
        else:
            grid = calibration.grid_at(Point(args.x, args.y))
            result = {"easting_m": grid.x, "northing_m": grid.y, "check_error_m": error}
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
