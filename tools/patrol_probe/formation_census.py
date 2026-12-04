"""Read formation membership and candidate ownership from one gameplay DB."""

import argparse
from collections import Counter, defaultdict
import importlib
import json
from pathlib import Path
import re
import struct
import sys

from analyze import index
from collect import file_info, read_db

WILD_ROOT_TYPE = 0xE2807E4E
WILD_SETTINGS_TYPE = 0x91573CD6
PATROL_CONFIG_TYPE = 0xFF90E7E7
FORMATION_TYPE = 0x3EFC05C5
REGISTRY_TYPE = 0x5768183B
NPC_TYPES = {0x8C5BEF63: "human", 0xC04603FD: "droid"}
STORY_SETTINGS = re.compile(r"WPCS_(?:(?:PR|SR|TR|WP)_PMC|WP_HUNTER_[AB])")
SLOT_PREFIX = bytes.fromhex("000000a8732eb000")


def incoming_matches(records, targets):
    """Keep tagged and untagged byte matches available for manual review."""
    encoded = {struct.pack("<Q", key): key for key in targets}
    pattern = re.compile(b"|".join(re.escape(key) for key in encoded))
    result = defaultdict(list)
    for key, record in records.items():
        if record.type_id == REGISTRY_TYPE:
            continue
        match = pattern.search(record.payload, 8)
        while match:
            result[encoded[match.group()]].append((key, match.start()))
            match = pattern.search(record.payload, match.start() + 1)
    return result


def typed_records(records, type_id):
    return {key: record for key, record in records.items() if record.type_id == type_id}


def formation_slots(formation, records):
    payload = formation.payload
    if len(payload) < 32:
        return None
    count, = struct.unpack_from("<I", payload, 13)
    if not count or len(payload) != 32 + 33 * count:
        return None
    slots = []
    for offset in range(30, 30 + 33 * count, 33):
        if payload[offset - 8:offset] != SLOT_PREFIX:
            return None
        key, = struct.unpack_from("<Q", payload, offset)
        target = records.get(key)
        slots.append({
            "id": f"0x{key:016x}",
            "name": target.name if target else None,
            "kind": NPC_TYPES.get(target.type_id, "other") if target else "unresolved",
        })
    return slots


def census(resources):
    records = index(resources, "selected archive")
    formations = typed_records(records, FORMATION_TYPE)
    configs = typed_records(records, PATROL_CONFIG_TYPE)
    settings = typed_records(records, WILD_SETTINGS_TYPE)
    roots = typed_records(records, WILD_ROOT_TYPE)
    if len(roots) != 1 or not formations or not configs or not settings:
        raise ValueError("Missing or ambiguous expected patrol record families")

    root_key, root = next(iter(roots.items()))
    incoming = incoming_matches(records, formations.keys() | configs.keys() | settings.keys())
    settings_offsets = {
        key: [offset for source, offset in incoming[key]
              if source == root_key and offset >= 18 and (offset - 18) % 9 == 0
              and root.payload[offset - 2:offset] == b"\x00\x01"]
        for key in settings
    }
    config_settings = {}
    for key in configs:
        config_settings[key] = {
            source for source, offset in incoming[key]
            if settings_offsets.get(source) and records[source].payload[offset - 2:offset] == b"\x79\x00"
        }

    def labels(keys):
        return sorted(records[source].name for source in keys)

    rows = []
    for key, formation in sorted(formations.items()):
        config_owners, other_owners = set(), set()
        for source, offset in incoming[key]:
            if source in configs and offset == 15 and records[source].payload[13:15] == b"\x01\x00":
                config_owners.add(source)
            else:
                other_owners.add(source)
        settings_owners = set().union(*(config_settings[source] for source in config_owners))
        other_config_users = {
            source for config in config_owners for source, offset in incoming[config]
            if source not in config_settings[config] or records[source].payload[offset - 2:offset] != b"\x79\x00"
        }
        slots = formation_slots(formation, records)
        if slots is None:
            member_kind = "unrecognized layout"
        else:
            kinds = {slot["kind"] for slot in slots}
            if len(kinds) == 1:
                member_kind = next(iter(kinds))
            elif kinds == {"human", "droid"}:
                member_kind = "human and droid"
            else:
                member_kind = "mixed or unresolved"
        rows.append({
            "name": formation.name,
            "id": f"0x{key:016x}",
            "count": len(slots) if slots is not None else None,
            "member_kind": member_kind,
            "slots": slots,
            "rooted_wild_settings": labels(settings_owners),
            "baseline_story_settings_leads": sorted(
                records[source].name for source in settings_owners
                if STORY_SETTINGS.fullmatch(records[source].name)
            ),
            "patrol_configs": labels(config_owners),
            "configs_without_rooted_wild_settings": labels(
                source for source in config_owners if not config_settings[source]
            ),
            "other_formation_byte_users": labels(other_owners),
            "other_config_byte_users": labels(other_config_users),
        })

    counts = Counter(
        (bool(row["rooted_wild_settings"]), row["member_kind"], row["count"]) for row in rows
    )
    return {
        "schema": 1,
        "db_records": len(records),
        "wild_settings": len(settings),
        "rooted_wild_settings": sum(bool(offsets) for offsets in settings_offsets.values()),
        "rooted_wild_config_records": sum(bool(owners) for owners in config_settings.values()),
        "formation_records": len(rows),
        "groups": [
            {"rooted_wild_route": rooted, "member_kind": kind, "count": count, "formations": total}
            for (rooted, kind, count), total in sorted(counts.items(), key=lambda item: str(item[0]))
        ],
        "formations": rows,
        "runtime_selection_verified": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path)
    parser.add_argument("knowledgebase", type=Path)
    parser.add_argument("--archive", type=Path, help="Inspect an explicit backup instead of the installed patch")
    args = parser.parse_args()
    game = args.game.resolve()
    archive = args.archive.resolve() if args.archive else game / "DataPC_patch_01.forge"
    tools_dir = args.knowledgebase.resolve() / "tools"
    try:
        for name in ("forge_inspect.py", "data_inspect.py"):
            if not (tools_dir / name).is_file():
                raise ValueError(f"Missing reviewed knowledgebase tool: {name}")
        sys.path.insert(0, str(tools_dir))
        fi = importlib.import_module("forge_inspect")
        di = importlib.import_module("data_inspect")
        oodle = di.Oodle(str(game / "oo2core_7_win64.dll"))
        if not oodle.ok:
            raise ValueError("Game Oodle DLL could not load")
        before = file_info(archive, archive.parent)
        records, _ = read_db(archive, fi, di, oodle)
        report = census(records)
        if file_info(archive, archive.parent) != before:
            raise ValueError("Selected archive changed during the census")
        report["archive"] = before
        print(json.dumps(report, indent=2))
    except (ImportError, OSError, ValueError, RuntimeError, struct.error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
