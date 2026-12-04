"""Build the offline viewer from private, previously generated map data."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAP_ID = "AUROA-HD-99cd5b07be5c"


def build(data, template, exchange):
    if data.get("map_id") != MAP_ID:
        raise ValueError("Wrong map ID")
    for key, count in (("catalog", 118), ("source", 926), ("legacy", 98)):
        if len(data[key]) != count:
            raise ValueError(f"Unexpected {key} count")
    if len(data["bivouacs"]["landmarks"]) != 98 or data["bivouacs"]["map_id"] != MAP_ID:
        raise ValueError("Wrong bivouac dataset")
    def encoded(value):
        return json.dumps(value, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    replacements = {
        "/*__CATALOG__*/[]": encoded(data["catalog"]),
        '/*__BIVOUACS__*/{"version":1,"map_id":ID,"landmarks":[]}': encoded(data["bivouacs"]),
        "/*__LEGACY__*/{}": encoded(data["legacy"]),
        "/*__SOURCE__*/[]": encoded(data["source"]),
        "/*__EXCHANGE__*/": exchange,
    }
    for token, value in replacements.items():
        if template.count(token) != 1:
            raise ValueError(f"Missing or duplicate placeholder: {token}")
        template = template.replace(token, value, 1)
    return template


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = build(json.loads(args.data.read_text(encoding="utf-8")),
                   (HERE / "viewer.template.html").read_text(encoding="utf-8"),
                   (HERE / "agent_exchange.js").read_text(encoding="utf-8"))
    with args.output.open("x", encoding="utf-8") as out:
        out.write(result)


if __name__ == "__main__":
    main()
