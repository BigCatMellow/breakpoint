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


def read_control(row):
    return Control(Point(*row["screen"]), Point(*row["grid"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calibration", type=Path)
    parser.add_argument("x", type=float, help="Horizontal pixel in the calibrated view")
    parser.add_argument("y", type=float, help="Vertical pixel in the calibrated view")
    args = parser.parse_args()
    try:
        data = json.loads(args.calibration.read_text(encoding="utf-8"))
        calibration = Calibration.from_controls(*(read_control(row) for row in data["fit"]))
        check = read_control(data["check"])
        residual = calibration.grid_at(check.screen) - check.grid
        error = math.hypot(residual.x, residual.y)
        limit = data["max_error_m"]
        if not math.isfinite(limit) or limit <= 0:
            raise ValueError("max_error_m must be positive and finite")
        if check.screen in (row.screen for row in map(read_control, data["fit"])):
            raise ValueError("The check point must be separate from the fit points")
        if error > limit:
            raise ValueError(f"Independent check missed by {error:.1f} m (limit {limit:.1f} m)")
        grid = calibration.grid_at(Point(args.x, args.y))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"easting_m": grid.x, "northing_m": grid.y, "check_error_m": error}))


if __name__ == "__main__":
    main()
