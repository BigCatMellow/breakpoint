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
    b"PHXEN": b"\x00\x10",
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


def build_index(game, forge_reader):
    index = {}
    for layer in LAYERS:
        archive = game / layer
        identities = set()
        for identity, kind, name, offset, size in forge_reader.forge_entries(str(archive)):
            if identity in identities:
                raise ValueError(f"Duplicate forge entry in {layer}: {identity:#x}")
            identities.add(identity)
            index[identity] = (archive, kind, name, offset, size)
    return index


def read_widget(identity, entry, reader, oodle):
    archive, kind, name, offset, size = entry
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
    return record.payload


def body_guid_offsets(body, indexed_name):
    """Locate the indexed dependency GUID inside its owner's Phoenix body."""
    try:
        guid = UUID(indexed_name[-36:])
    except ValueError:
        return []
    offsets = []
    offset = body.find(guid.bytes_le)
    while offset != -1:
        offsets.append(offset)
        offset = body.find(guid.bytes_le, offset + 1)
    return offsets


def trace_nodes(index, roots, reader, oodle, depth, body_links=False):
    pending = deque((identity, 0) for identity in roots)
    seen = set()
    result = []
    while pending:
        identity, level = pending.popleft()
        if identity in seen:
            continue
        seen.add(identity)
        archive, _, name, _, _ = index[identity]
        payload = read_widget(identity, index[identity], reader, oodle)
        try:
            body_size, dependencies = widget_info(payload, name)
        except ValueError as error:
            result.append({"id": hex(identity), "name": name, "forge": archive.name,
                           "unparsed": str(error)})
            continue
        edges = []
        for item in dependencies:
            child_name = index[item][2] if item in index else None
            edge = {"id": hex(item), "name": child_name}
            if body_links and child_name is not None:
                edge["body_guid_offsets"] = body_guid_offsets(payload[17:17 + body_size], child_name)
            edges.append(edge)
        result.append({"id": hex(identity), "name": name, "forge": archive.name,
                       "body_size": body_size, "dependencies": edges})
        if level < depth:
            pending.extend((item, level + 1) for item in dependencies
                           if item in index and index[item][1] == WIDGET_TYPE)
    return result


def trace_owners(index, roots, reader, oodle):
    confirmed = {identity: [] for identity in roots}
    unparsed = {identity: [] for identity in roots}
    needles = {identity: struct.pack("<Q", identity) for identity in roots}
    scanned = 0
    parsed = 0
    unreadable = 0
    for identity, entry in index.items():
        archive, kind, name, _, _ = entry
        if kind != WIDGET_TYPE:
            continue
        scanned += 1
        owner = {"id": hex(identity), "name": name, "forge": archive.name}
        try:
            payload = read_widget(identity, entry, reader, oodle)
        except (RuntimeError, ValueError, struct.error):
            unreadable += 1
            continue
        try:
            _, dependencies = widget_info(payload, name)
        except ValueError as error:
            if len(payload) >= 17:
                body_size, = struct.unpack_from("<I", payload, 13)
                for target, needle in needles.items():
                    if needle in payload[17 + body_size:]:
                        unparsed[target].append({**owner, "reason": str(error)})
            continue
        parsed += 1
        for target in confirmed.keys() & set(dependencies):
            confirmed[target].append(owner)
    return {"scanned": scanned, "parsed": parsed, "unreadable": unreadable, "targets": [
        {"id": hex(target), "name": index[target][2],
         "confirmed_owners": confirmed[target], "unparsed_trailer_matches": unparsed[target]}
        for target in roots
    ]}


def trace(game, forge_reader, reader, depth, roots=(ENEMY_MARKER,), owners=False, body_links=False):
    oodle = reader.Oodle(str(game / "oo2core_7_win64.dll"))
    if not oodle.ok:
        raise ValueError("The installed Windows Oodle DLL could not load")
    index = build_index(game, forge_reader)
    for identity in roots:
        if identity not in index or index[identity][1] != WIDGET_TYPE:
            raise ValueError(f"No Phoenix resource for {identity:#x} in the indexed UI layers")
    if owners:
        return trace_owners(index, roots, reader, oodle)
    return trace_nodes(index, roots, reader, oodle, depth, body_links)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path)
    parser.add_argument("knowledgebase", type=Path)
    parser.add_argument("--depth", type=int, choices=range(4), default=2)
    parser.add_argument("--root", type=lambda value: int(value, 0), action="append",
                        help="Phoenix class ID, repeatable. Defaults to the enemy HUD marker.")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--owners", action="store_true",
                        help="Find incoming dependency edges instead of walking children.")
    output.add_argument("--body-links", action="store_true",
                        help="Locate confirmed dependency GUIDs within each widget body.")
    args = parser.parse_args()
    sys.path.insert(0, str(args.knowledgebase.resolve() / "tools"))
    try:
        import data_inspect
        import forge_inspect

        roots = tuple(dict.fromkeys(args.root)) if args.root else (ENEMY_MARKER,)
        report = trace(args.game.resolve(), forge_inspect, data_inspect, args.depth,
                       roots, args.owners, args.body_links)
        print(json.dumps(report, indent=2))
    except (ImportError, OSError, RuntimeError, ValueError, struct.error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
