import unittest
from types import SimpleNamespace as R
from mark_config import MARK_TYPE, summarize_mark_configs


def config(name, cid, changed=False):
    return R(name=name, type_id=MARK_TYPE,
             payload=cid.to_bytes(8, 'little') + bytes([changed]) + bytes(16))


def soldier(cid, tag=b'\x01\x00'):
    payload = bytearray(463)
    payload[13:15] = tag
    payload[15:23] = cid.to_bytes(8, 'little')
    return R(name='SC_TGT_Test', type_id=0, payload=bytes(payload))


class MarkTests(unittest.TestCase):
    def test_compare_excludes_identity(self):
        report = summarize_mark_configs([config('A', 1), config('B', 2, True)])
        self.assertEqual(report['comparisons'][0]['changed_body_offsets'], [8])

    def test_reference_resolution(self):
        report = summarize_mark_configs([config('A', 1), soldier(1),
                                         soldier(1, b'\x03\x00'), soldier(2)])
        self.assertEqual(report['soldier_references'], [
            {'soldier': 'SC_TGT_Test', 'offset': 15, 'config': 'A'}])

    def test_duplicate_ids_and_unknown_sizes(self):
        report = summarize_mark_configs([config('A', 1), config('B', 1),
                                         R(name='Short', type_id=MARK_TYPE, payload=b'x'),
                                         soldier(1)])
        self.assertEqual(report['duplicate_class_id_count'], 1)
        self.assertEqual(report['unexpected_sizes'], [{'name': 'Short', 'size': 1}])
        self.assertEqual(report['soldier_references'], [])
        self.assertEqual(report['comparisons'], [])

    def test_empty(self):
        self.assertEqual(summarize_mark_configs([])['config_count'], 0)


if __name__ == '__main__':
    unittest.main()
