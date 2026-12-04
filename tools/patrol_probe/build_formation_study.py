"""Build and verify a private gameplay DB container from an explicit formation plan."""

import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys

from analyze import index
from collect import DB_ID, file_info


FORMATION = 0x3EFC05C5
INFANTRY = 0x8C5BEF63
SLOT_SIZE = 33
FIRST_DESCRIPTOR = 30
FIXED_SIZE = 32
PRIVATE = Path(__file__).resolve().parents[2] / "private"


def descriptor_ids(record, identities):
    payload = record.payload
    if record.type_id != FORMATION or len(payload) < FIXED_SIZE:
        raise ValueError(f"{record.name}: expected a formation payload")
    count, = struct.unpack_from("<I", payload, 13)
    if not 1 <= count <= 6 or len(payload) != FIXED_SIZE + count * SLOT_SIZE:
        raise ValueError(f"{record.name}: unsupported formation size or count")
    result = []
    for offset in range(FIRST_DESCRIPTOR, FIRST_DESCRIPTOR + count * SLOT_SIZE, SLOT_SIZE):
        identity, = struct.unpack_from("<Q", payload, offset)
        descriptor = identities.get(identity)
        if descriptor is None or descriptor.type_id != INFANTRY:
            raise ValueError(f"{record.name}: slot does not resolve to an infantry descriptor")
        result.append(identity)
    return result


def replacement(target, donor, extra, identities):
    original_slots = descriptor_ids(target, identities)
    donor_slots = descriptor_ids(donor, identities)
    payload = bytearray(donor.payload)
    if not extra or len(original_slots) + len(extra) != len(donor_slots):
        raise ValueError(f"{target.name}: donor count must equal original plus additions")
    if any(identity not in original_slots for identity in extra):
        raise ValueError(f"{target.name}: additions must reuse its existing infantry descriptors")
    original = target.payload
    if payload[8:13] != original[8:13] or payload[17:22] != original[17:22] or payload[-10:] != original[-10:]:
        raise ValueError(f"{target.name}: donor framing differs from original")
    payload[:8] = original[:8]
    for slot, identity in enumerate(original_slots + extra):
        struct.pack_into("<Q", payload, FIRST_DESCRIPTOR + slot * SLOT_SIZE, identity)
    return bytes(payload)


def planned_updates(records, edits):
    identities = index(records, "input patch DB")
    by_name = {}
    for record in records:
        by_name.setdefault(record.name, []).append(record)

    def unique(name):
        candidates = by_name.get(name, [])
        if len(candidates) != 1:
            raise ValueError(f"Expected exactly one record named {name!r}")
        return candidates[0]

    changes = {}
    for edit in edits:
        target = unique(edit["target"])
        donor = unique(edit["donor"])
        extra = [struct.unpack_from("<Q", unique(name).payload)[0] for name in edit["add"]]
        identity, = struct.unpack_from("<Q", target.payload)
        if identity in changes:
            raise ValueError(f"Duplicate target {target.name}")
        changes[identity] = replacement(target, donor, extra, identities)
    if not changes:
        raise ValueError("The plan contains no edits")
    return changes


def serialize_records(metadata, files, records, rows, changes):
    if len(rows) != len(records):
        raise ValueError("Metadata record count differs from files stream")
    edited_meta = [metadata[:2]]
    edited_files = []
    for i, (record, (meta_offset, identity, frame_size)) in enumerate(zip(records, rows)):
        next_record = records[i + 1].offset if i + 1 < len(records) else len(files)
        next_meta = rows[i + 1][0] if i + 1 < len(rows) else len(metadata)
        frame = files[record.offset:next_record]
        meta_row = metadata[meta_offset:next_meta]
        if identity != struct.unpack_from("<Q", record.payload)[0] or frame_size != len(frame):
            raise ValueError(f"{record.name}: metadata identity or frame size differs")
        new_payload = changes.get(identity)
        if new_payload is not None:
            name_and_header = frame[8:len(frame) - len(record.payload)]
            frame = struct.pack("<Ii", record.type_id, len(new_payload)) + name_and_header + new_payload
            meta_row = meta_row[:8] + struct.pack("<I", len(frame)) + meta_row[12:]
        edited_meta.append(meta_row)
        edited_files.append(frame)
    return b"".join(edited_meta), b"".join(edited_files)


def build(args, reader, wrapper, plan):
    forge = args.forge.resolve(strict=True)
    input_info = file_info(forge, forge.parent)
    if input_info["sha256"] != plan["input_sha256"].lower():
        raise ValueError("Forge SHA-256 does not match the reviewed input")
    oodle_path = str(args.game.resolve() / "oo2core_7_win64.dll")
    oodle = reader.Oodle(oodle_path)
    if not oodle.ok:
        raise ValueError("Could not load the installed 64-bit Windows Oodle DLL")
    entries = list(reader.forge_lookup(str(forge), [str(DB_ID)]))
    if len(entries) != 1:
        raise ValueError("Expected exactly one gameplay DB entry")
    original = entries[0][2]
    metadata, files = reader.read_container_bytes(original, oodle)
    records, end = reader.walk(files)
    rows, meta_end = wrapper.meta_rows(metadata)
    if end != len(files) or meta_end != len(metadata):
        raise ValueError("Incomplete input database framing")
    changes = planned_updates(records, plan["edits"])
    edited_meta, edited_files = serialize_records(metadata, files, records, rows, changes)
    compress = wrapper._compressor(oodle_path)
    if wrapper.build_cfd(metadata, compress) + wrapper.build_cfd(files, compress) != original:
        raise ValueError("Could not reproduce the original compressed container")
    rebuilt = wrapper.build_cfd(edited_meta, compress) + wrapper.build_cfd(edited_files, compress)
    if reader.read_container_bytes(rebuilt, oodle) != (edited_meta, edited_files):
        raise ValueError("Rebuilt container failed round trip")
    edited, end = reader.walk(edited_files)
    if end != len(edited_files) or len(edited) != len(records):
        raise ValueError("Unexpected edited record framing")
    edited_rows, meta_end = wrapper.meta_rows(edited_meta)
    if len(edited_rows) != len(edited) or meta_end != len(edited_meta):
        raise ValueError("Unexpected edited metadata framing")
    for i, (before, after, (_, identity, _), (_, new_identity, new_size)) in enumerate(
        zip(records, edited, rows, edited_rows, strict=True)
    ):
        if (before.type_id, before.name, before.header) != (after.type_id, after.name, after.header):
            raise ValueError(f"Unexpected record header change for {before.name}")
        next_offset = edited[i + 1].offset if i + 1 < len(edited) else end
        if new_identity != identity or new_size != next_offset - after.offset:
            raise ValueError(f"Unexpected edited metadata for {before.name}")
        if after.payload != changes.get(identity, before.payload):
            raise ValueError(f"Unexpected payload change for {before.name}")
    if file_info(forge, forge.parent) != input_info:
        raise ValueError("Input forge changed during package preparation")
    return rebuilt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game", type=Path)
    parser.add_argument("knowledgebase", type=Path)
    parser.add_argument("forge", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(args.knowledgebase.resolve() / "tools"))
    try:
        import clothwrap
        import data_inspect

        output = args.output.resolve()
        if not output.is_relative_to(PRIVATE.resolve()) or output.is_relative_to(args.game.resolve()):
            raise ValueError("Output must be in the repository's ignored private directory outside the game")
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        rebuilt = build(args, data_inspect, clothwrap, plan)
        with output.open("xb") as stream:
            stream.write(rebuilt)
        print(json.dumps({"sha256": hashlib.sha256(rebuilt).hexdigest(),
                          "size": len(rebuilt), "changed_records": len(plan["edits"])}))
    except (ImportError, OSError, RuntimeError, ValueError, KeyError, TypeError, struct.error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
