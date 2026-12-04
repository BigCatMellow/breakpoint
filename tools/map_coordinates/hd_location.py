"""Resolve a full Auroa HD location code and optionally crop the private tile ZIP."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

MAP_ID = "AUROA-HD-99cd5b07be5c"
SIZE = 60160
TILE = 1024
SOURCE_SHA256 = "99cd5b07be5c21ae431a4dd16538bd5719b79eebd760861ebc3fdcb78c39e111"
ZIP_SHA256 = "2e572d6bdff11716ee3a3b6e2067c78b2f013cf83b9ff35cfbae1fc745c5c9e3"


def resolve(code):
    match = re.fullmatch(
        re.escape(MAP_ID) + r" X=(\d{1,4}(?:\.\d{1,3})?) Y=(\d{1,4}(?:\.\d{1,3})?)",
        code.strip(), re.ASCII,
    )
    if not match:
        raise ValueError("Use the complete map ID and X/Y code (up to three decimals)")
    x, y = map(float, match.groups())
    if not (0 <= x <= 1000 and 0 <= y <= 1000):
        raise ValueError("Coordinates outside 0–1000")
    return x * SIZE / 1000, y * SIZE / 1000


def crop(archive, output, px, py, span):
    from PIL import Image, ImageDraw

    if not 128 <= span <= 4096:
        raise ValueError("Crop span must be 128–4096 source pixels")
    if output.suffix.lower() != ".png":
        raise ValueError("Output must be a PNG")
    # Keep one handle open so hashing and ZIP reading refer to the same file.
    with archive.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != ZIP_SHA256:
            raise ValueError("Archive hash differs from canonical HD package")
        source.seek(0)
        left = max(0, min(SIZE - span, round(px - span / 2)))
        top = max(0, min(SIZE - span, round(py - span / 2)))
        right, bottom = left + span, top + span
        canvas = Image.new("RGB", (span, span))
        with ZipFile(source) as z:
            for ty in range(top // TILE, (bottom - 1) // TILE + 1):
                for tx in range(left // TILE, (right - 1) // TILE + 1):
                    sx, sy = tx * TILE, ty * TILE
                    with z.open(f"tiles/6/{tx}_{ty}.jpg") as f, Image.open(f) as im:
                        if im.size != (min(TILE, SIZE-sx), min(TILE, SIZE-sy)):
                            raise ValueError("Unexpected tile dimensions")
                        a, b = max(left, sx), max(top, sy)
                        c, d = min(right, sx+im.width), min(bottom, sy+im.height)
                        canvas.paste(im.crop((a-sx, b-sy, c-sx, d-sy)), (a-left, b-top))
        draw = ImageDraw.Draw(canvas)
        x = min(span-1, max(0, round(px-left)))
        y = min(span-1, max(0, round(py-top)))
        for color, width in [("black", 5), ("yellow", 2)]:
            draw.ellipse((x-12, y-12, x+12, y+12), outline=color, width=width)
            draw.line((x-20, y, x+20, y), fill=color, width=width)
            draw.line((x, y-20, x, y+20), fill=color, width=width)
        with output.open("xb") as f:
            canvas.save(f, "PNG")
    return [left, top, right, bottom]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("code")
    p.add_argument("--archive", type=Path)
    p.add_argument("--output", type=Path)
    p.add_argument("--span", type=int, default=1536)
    a = p.parse_args()
    try:
        if bool(a.archive) != bool(a.output):
            raise ValueError("Provide both --archive and --output, or neither")
        x, y = resolve(a.code)
        result = {"map_id": MAP_ID, "source_sha256": SOURCE_SHA256,
                  "pixel_edge_xy": [x, y], "units": "source-image pixels, not game meters"}
        if a.archive:
            result["crop_bounds_xyxy"] = crop(a.archive, a.output, x, y, a.span)
        print(json.dumps(result))
    except (OSError, ValueError, KeyError, ImportError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
