"""Read dependency metadata for Breakpoint's Phoenix HUD widgets."""

import argparse
from collections import deque
import json
from pathlib import Path
import struct
import sys
from uuid import UUID


WIDGET_TYPE = 0xDB8D8983
LAYERS = ("DataPC_extra.forge", "DataPC_extra_patch_01.forge")
ENEMY_MARKER = 0x1B053B2AD94
DEPENDENCY_HEADERS = {
    b"PHXWI": b"\x00\x01",
    b"PHXCP": b"\x00\x11",
    b"PHXGO": b"\x00\x07",
}


def widget_info(payload, name):
    magic = payload[17:22]
    if magic not in DEPENDENCY_HEADERS:
        raise ValueError(f"{name}: unsupported Phoenix body signature {magic!r}")
    body_size, = struct.unpack_from("<I", payload, 13)
    tail = payload[17 + body_size:]
    if body_size < 5 or len(tail) < 58:
        raise ValueError(f"{name}: incomplete widget dependency metadata")
    guid_size, = struct.unpack_from("<I", tail, 4)
    if guid_size != 36 or tail[44:46] != DEPENDENCY_HEADERS[magic]:
        raise ValueError(f"{name}: unrecognized widget dependency header")
    guid = UUID(tail[8:44].decode("ascii"))
    if not name.lower().endswith(str(guid)):
        raise ValueError(f"{name}: widget GUID differs from indexed name")
    count, = struct.unpack_from("<I", tail, 46)
    end = 50 + count * 10
    if len(tail) != end + 8:
        raise ValueError(f"{name}: dependency count does not match trailer size")
    dependencies = []
    for offset in range(50, end, 10):
        if tail[offset:offset + 2] != b"\x01\x01":
            raise ValueError(f"{name}: unknown dependency tag")
        identity, = struct.unpack_from("<Q", tail, offset + 2)
        dependencies.append(identity)
    return body_size, dependencies


def trace(game, forge_reader, reader, depth):
    oodle = reader.Oodle(str(game / "oo2core_7_win64.dll"))
    if not oodle.ok:
        raise ValueError("The installed Windows Oodle DLL could not load")
    index = {}
    for layer in LAYERS:
        archive = game / layer
        identities = set()
        for identity, kind, name, offset, size in forge_reader.forge_entries(str(archive)):
            if identity in identities:
                raise ValueError(f"Duplicate forge entry in {layer}: {identity:#x}")
            identities.add(identity)
            index[identity] = (archive, kind, name, offset, size)
    pending = deque([(ENEMY_MARKER, 0)])
    seen = set()
    result = []
    while pending:
        identity, level = pending.popleft()
        if identity in seen:
            continue
        seen.add(identity)
        archive, kind, name, offset, size = index[identity]
        with archive.open("rb") as stream:
            stream.seek(offset)
            container = stream.read(size)
        if len(container) != size:
            raise ValueError(f"{name}: incomplete forge entry")
        _, files = reader.read_container_bytes(container, oodle)
        records, end = reader.walk(files)
        if end != len(files) or len(records) != 1 or records[0].type_id != kind:
            raise ValueError(f"{name}: unexpected widget resource framing")
        record = records[0]
        if record.payload[:8] != struct.pack("<Q", identity):
            raise ValueError(f"{name}: widget identity differs from index")
        try:
            body_size, dependencies = widget_info(record.payload, name)
        except ValueError as error:
            result.append({"id": hex(identity), "name": name, "forge": archive.name,
                           "unparsed": str(error)})
            continue
        result.append({"id": hex(identity), "name": name, "forge": archive.name,
                       "body_size": body_size,
                       "dependencies": [
                           {"id": hex(item), "name": index[item][2] if item in index else None}
                           for item in dependencies
                       ]})
        if level < depth:
            pending.extend((item, level + 1) for item in dependencies
                           if item in index and index[item][1] == WIDGET_TYPE)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path)
    parser.add_argument("knowledgebase", type=Path)
    parser.add_argument("--depth", type=int, choices=range(4), default=2)
    args = parser.parse_args()
    sys.path.insert(0, str(args.knowledgebase.resolve() / "tools"))
    try:
        import data_inspect
        import forge_inspect

        report = trace(args.game.resolve(), forge_inspect, data_inspect, args.depth)
        print(json.dumps(report, indent=2))
    except (ImportError, OSError, RuntimeError, ValueError, struct.error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
