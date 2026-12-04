"""Read candidate bivouac anchors from the installed Breakpoint world map."""

import argparse
import json
import math
from pathlib import Path
import re
import struct
import sys


WORLD_ENTRY = 0x146CE522838
WORLD_FORGE = "DataPC_TGT_WorldMap_Bootstrap_Split_patch_01.forge"
PORTAL_TYPE = 0x7C00F6AF
ENTITY_TYPE = 0x0984415E
PORTAL_NAME = re.compile(r"WorldTransitionPortal-Bivouac_([A-Z]\d+-B\d+)")


def translation(payload):
    if len(payload) < 78:
        raise ValueError("Truncated bivouac transform")
    matrix = struct.unpack_from("<16f", payload, 14)
    if not all(math.isfinite(value) for value in matrix):
        raise ValueError("Bivouac transform contains a non-finite value")
    if any(abs(matrix[index]) > 1e-5 for index in (3, 7, 11)) or abs(matrix[15] - 1) > 1e-5:
        raise ValueError("Bivouac transform is not affine")
    axes = [matrix[index:index + 3] for index in (0, 4, 8)]
    for i, axis in enumerate(axes):
        for j, other in enumerate(axes):
            dot = sum(a * b for a, b in zip(axis, other))
            if abs(dot - int(i == j)) > 0.001:
                raise ValueError("Bivouac transform axes are not orthonormal")
    return matrix[12:15]


def anchors(records, province):
    by_id = {record.payload[:8]: record for record in records}
    if len(by_id) != len(records):
        raise ValueError("Duplicate world map resource identity")
    result = {}
    for record in records:
        match = PORTAL_NAME.fullmatch(record.name)
        if not match or match.group(1).partition("-")[0] != province:
            continue
        if record.type_id != PORTAL_TYPE or len(record.payload) != 55:
            raise ValueError(f"Unexpected portal layout for {record.name}")
        target = by_id.get(record.payload[19:27])
        if target is None or target.type_id != ENTITY_TYPE or target.name != "DSC_Bivouac_FP":
            raise ValueError(f"Unexpected fast-travel target for {record.name}")
        code = match.group(1)
        if code in result:
            raise ValueError(f"Duplicate portal for {code}")
        result[code] = translation(target.payload)
    if not result:
        raise ValueError(f"No candidate bivouacs for province {province}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path)
    parser.add_argument("knowledgebase", type=Path)
    parser.add_argument("--province", default="N01")
    args = parser.parse_args()
    sys.path.insert(0, str(args.knowledgebase.resolve() / "tools"))
    try:
        import data_inspect as reader

        oodle = reader.Oodle(str(args.game.resolve() / "oo2core_7_win64.dll"))
        if not oodle.ok:
            raise ValueError("The installed 64-bit Windows Oodle DLL could not load")
        archive = args.game.resolve() / WORLD_FORGE
        entries = list(reader.forge_lookup(str(archive), [str(WORLD_ENTRY)]))
        if len(entries) != 1:
            raise ValueError("Expected one TGT_WorldMap entry in the bootstrap patch")
        _, files = reader.read_container_bytes(entries[0][2], oodle)
        records, end = reader.walk(files)
        if end != len(files):
            raise ValueError("Incomplete world map resource walk")
        print(json.dumps(anchors(records, args.province.upper()), indent=2, sort_keys=True))
    except (ImportError, OSError, RuntimeError, ValueError, struct.error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
