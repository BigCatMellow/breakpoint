import struct
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import UUID

from widget_graph import WIDGET_TYPE, body_guid_offsets, trace_owners, widget_info


GUID = "12345678-1234-1234-1234-123456789abc"
TARGET = 71


def widget_payload(identity, dependencies, header=b"\x00\x01", body=b"PHXWI"):
    prefix = struct.pack("<QI", identity, WIDGET_TYPE) + b"\x00"
    trailer = struct.pack("<II", 0, 36) + GUID.encode("ascii") + header
    trailer += struct.pack("<I", len(dependencies))
    trailer += b"".join(b"\x01\x01" + struct.pack("<Q", target) for target in dependencies)
    return prefix + struct.pack("<I", len(body)) + body + trailer + bytes(8)


class WidgetGraphTests(unittest.TestCase):
    def test_body_guid_offsets_find_repeated_serialized_links(self):
        guid = UUID(GUID)
        body = b"PHXWI" + guid.bytes_le + guid.bytes + guid.bytes_le
        self.assertEqual(body_guid_offsets(body, f"Child_{GUID}"), [5, 37])
        self.assertEqual(body_guid_offsets(body, "Unnamed child"), [])

    def test_enum_trailer_requires_enum_header(self):
        data = widget_payload(72, [TARGET], header=b"\x00\x10", body=b"PHXEN")
        self.assertEqual(widget_info(data, f"Enum_{GUID}"), (5, [TARGET]))
        wrong = widget_payload(72, [TARGET], body=b"PHXEN")
        with self.assertRaisesRegex(ValueError, "dependency header"):
            widget_info(wrong, f"Enum_{GUID}")

    def test_truncated_trailer_does_not_expose_verified_dependencies(self):
        data = widget_payload(72, [TARGET])[:-1]
        with self.assertRaisesRegex(ValueError, "dependency count"):
            widget_info(data, f"Owner_{GUID}")

    def test_owner_audit_distinguishes_parsed_trailer_from_other_matches(self):
        archive = Path("DataPC_extra.forge")
        index = {
            identity: (archive, WIDGET_TYPE, f"Widget_{GUID}", 0, 0)
            for identity in (TARGET, 72, 73, 74)
        }
        payloads = {
            TARGET: widget_payload(TARGET, []),
            72: widget_payload(72, [TARGET, TARGET]),
            73: widget_payload(73, [TARGET], header=b"\x00\xff"),
            74: widget_payload(74, [], body=b"PHXWI" + struct.pack("<Q", TARGET)),
        }
        with patch("widget_graph.read_widget", side_effect=lambda identity, *_: payloads[identity]):
            report = trace_owners(index, [TARGET], reader=None, oodle=None)
        self.assertEqual(report["scanned"], 4)
        self.assertEqual(report["parsed"], 3)
        result, = report["targets"]
        self.assertEqual([owner["id"] for owner in result["confirmed_owners"]], [hex(72)])
        self.assertEqual([owner["id"] for owner in result["unparsed_trailer_matches"]], [hex(73)])


if __name__ == "__main__":
    unittest.main()
