"""Convert tacmap screenshot pixels to the Auroa Agent Toolkit image grid."""

import argparse
import json
from pathlib import Path

from calibration import Calibration, Control, Point


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bivouacs", type=Path, help="Toolkit auroa-bivouacs-named.json")
    parser.add_argument("controls", type=Path, help="JSON object mapping three bivouac names to screenshot pixels")
    parser.add_argument("x", type=float, nargs="?")
    parser.add_argument("y", type=float, nargs="?")
    parser.add_argument("--overlay-config", type=Path, metavar="FINGERPRINT")
    args = parser.parse_args()
    has_pixels = args.x is not None or args.y is not None
    if args.overlay_config and has_pixels:
        parser.error("Use --overlay-config without pixel coordinates")
    if not args.overlay_config and (args.x is None or args.y is None):
        parser.error("Provide both pixel coordinates or --overlay-config")

    try:
        catalog = json.loads(args.bivouacs.read_text(encoding="utf-8-sig"))
        if catalog["version"] != 1 or catalog["map_id"] != "AUROA-HD-99cd5b07be5c":
            raise ValueError("Unsupported Toolkit map revision")
        measured = json.loads(args.controls.read_text(encoding="utf-8-sig"))
        if len(measured) != 3:
            raise ValueError("Exactly three named screenshot controls are required")
        controls = []
        for name, pixel in measured.items():
            matches = [row for row in catalog["landmarks"] if row["name"].casefold() == name.casefold()]
            if len(matches) != 1:
                raise ValueError(f"Expected exactly one Toolkit bivouac named {name}")
            landmark, = matches
            controls.append(Control(Point(*pixel), Point(landmark["x"], landmark["y"])))
        calibration = Calibration.from_controls(*controls)
        if args.overlay_config:
            fingerprint = json.loads(args.overlay_config.read_text(encoding="utf-8-sig"))
            left, top, width, height = fingerprint["map"]
            if any(not (left <= c.screen.x < left + width and top <= c.screen.y < top + height)
                   for c in controls):
                raise ValueError("All three controls must be within the fingerprinted map rectangle")
            result = {**fingerprint, "map_id": catalog["map_id"], "transform": calibration.affine()}
            print(json.dumps(result, allow_nan=False))
            return
        grid = calibration.grid_at(Point(args.x, args.y))
        if not (0 <= grid.x <= 1000 and 0 <= grid.y <= 1000):
            raise ValueError("Point falls outside the Toolkit map grid")
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))

    print(json.dumps({
        "map_id": catalog["map_id"],
        "x": round(grid.x, 3),
        "y": round(grid.y, 3),
        "status": "provisional until independently checked",
    }, allow_nan=False))


if __name__ == "__main__":
    main()
