import hashlib
from pathlib import Path
import struct
import tempfile
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch
from analyze import analyze, compare_mod, differences
from collect import collect, inventory, read_db


def record(key, name='Other', body=b'', typ=99, header=b'\0'):
    return NS(name=name, type_id=typ, header=header,
              payload=struct.pack('<Q', key) + body)


class PatrolTests(unittest.TestCase):
    def test_analytical_union_retains_base_only_candidates(self):
        base = [record(1, 'Patrol', b'old'), record(2, body=b'kept')]
        report = analyze(base, [record(1, 'Patrol', b'new')])
        self.assertEqual(report['effective_count'], 2)
        self.assertEqual(report['records'][0]['layer'], 'patch')
        self.assertEqual(report['records'][0]['sha256'], hashlib.sha256(record(1, 'Patrol', b'new').payload).hexdigest())
        self.assertEqual(len(report['base_patch_differences']), 1)

    def test_type_seed_unnamed_and_incoming_from_unrelated(self):
        records = [record(1, '', typ=0xe2807e4e),
                   record(2, body=b'x\x01\0' + struct.pack('<Q', 1))]
        result = analyze(records, [])
        edge = result['candidate_reference_matches'][0]
        self.assertEqual(edge['source'], '0x0000000000000002')
        self.assertEqual(edge['payload_offset'], 11)
        self.assertTrue(edge['preceded_by_0100'])
        self.assertEqual(len(result['records']), 2)

    def test_outgoing_and_non_tagged_match_label(self):
        result = analyze([record(1, 'Patrol', struct.pack('<Q', 2)), record(2)], [])
        self.assertFalse(result['candidate_reference_matches'][0]['preceded_by_0100'])
        self.assertEqual(result['candidate_reference_matches'][0]['payload_offset'], 8)

    def test_duplicate_ids_rejected_in_either_layer(self):
        for base, override in [([record(1), record(1)], []), ([], [record(1), record(1)])]:
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                analyze(base, override)

    def test_malformed_identity_and_cross_layer_type_rejected(self):
        for item in [NS(name='Bad', payload=b'x'), record(0)]:
            with self.assertRaises(ValueError):
                analyze([item], [])
        with self.assertRaisesRegex(ValueError, 'Type changed'):
            analyze([record(1)], [record(1, typ=4)])

    def test_variants_ignore_only_identity_and_report_header_separately(self):
        a, b = record(1, 'Patrol', b'ab'), record(2, 'Patrol', b'ac')
        result = analyze([a, b], [])
        self.assertEqual(result['same_type_same_size_comparisons'][0]['payload_offsets'], [9])
        changed = analyze([a], [record(1, 'Patrol', b'ab', header=b'new')])
        self.assertEqual(len(changed['base_patch_differences']), 1)
        self.assertEqual(differences(b'12345678ab', b'12345678a'), [9])

    def test_world_names_are_candidates_but_not_decoded_semantics(self):
        report = analyze([record(1, 'RoadEvents_MainIsland'),
                          record(2, 'RegionLayout'), record(3, 'EntityGroup')], [])
        self.assertEqual(report['candidate_count'], 3)
        self.assertIn('whole containers', report['interpretation'])
        self.assertFalse(report['runtime_selection_verified'])

    def test_no_payload_bytes_in_report(self):
        result = analyze([record(1, 'Patrol', b'PRIVATE_PAYLOAD')], [])
        import json
        self.assertNotIn('PRIVATE_PAYLOAD', json.dumps(result))

    def test_inventory_is_read_only_and_skips_symlinks(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'mod.bin').write_bytes(b'private')
            try:
                (root / 'alias').symlink_to(root / 'mod.bin')
            except OSError:
                pass
            result = inventory(root)
            self.assertEqual([r['file'] for r in result], ['mod.bin'])
            self.assertEqual((root / 'mod.bin').read_bytes(), b'private')
            self.assertNotIn(temp, str(result))

    def test_incomplete_database_and_ambiguous_entry_rejected(self):
        fi = NS(parse_forge_index=lambda _: (1, 1, [(0x104634F921, 1, 'DB')]))
        di = NS(forge_lookup=lambda *_: [(1, 'DB', b'x')],
                read_container_bytes=lambda *_: (None, b'123'), walk=lambda _: ([], 2))
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            read_db(Path('copy.forge'), fi, di, None)
        fi.parse_forge_index = lambda _: (1, 1, [])
        with self.assertRaisesRegex(ValueError, 'exactly one'):
            read_db(Path('copy.forge'), fi, di, None)

    def test_mod_comparison_uses_current_patch_and_preserves_absent_records(self):
        base = [record(1, 'Patrol', b'old'), record(2)]
        override = [record(1, 'Patrol', b'now')]
        self.assertEqual(compare_mod(base, override, override)['changes'], [])
        self.assertFalse(compare_mod(base, override, override)['runtime_selection_verified'])
        changed = compare_mod(base, override, [record(1, 'Patrol', b'new')])
        self.assertEqual(changed['changes'][0]['payload_offsets'], [9])
        self.assertEqual(len(changed['changes']), 1)
        with self.assertRaisesRegex(ValueError, 'record type'):
            compare_mod(base, override, [record(1, typ=3)])

    def test_collector_orchestration_mocked_io_and_no_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            game, kb = root / 'game', root / 'kb'
            game.mkdir()
            (kb / 'tools').mkdir(parents=True)
            for name in ['GRB.exe', 'oo2core_7_win64.dll', 'DataPC.forge', 'DataPC_patch_01.forge']:
                (game / name).write_bytes(b'synthetic')
            for name in ['forge_inspect.py', 'data_inspect.py']:
                (kb / 'tools' / name).write_text('')
            (game / 'DataPC_TGT_WorldMap_Bootstrap_Split.forge').write_bytes(b'world')
            (game / 'DataPC_patch_02.forge').write_bytes(b'unexamined')
            (game / 'DataPC_patch_05_MyPatrol.forge').write_bytes(b'suffixed')
            before = {p.name: p.read_bytes() for p in game.iterdir()}
            fi = NS(parse_forge_index=lambda name: (1, 1, [(0x104634F921, 1, 'DB')])
                    if Path(name).name in ('DataPC.forge', 'DataPC_patch_01.forge')
                    else (1, 1, [(42, 2, 'RoadEvents_MainIsland')]))
            di = NS(Oodle=lambda _: NS(ok=True),
                    forge_lookup=lambda *_: [(1, 'DB', b'x')],
                    read_container_bytes=lambda *_: (None, b'x'),
                    walk=lambda _: ([record(1, 'Patrol')], 1))
            with patch('collect.platform.system', return_value='TestOS'), patch(
                    'collect.subprocess.check_output', side_effect=['revision', '']), patch(
                    'collect.importlib.import_module', side_effect=[fi, di]):
                result = collect(game, kb, index_all_forges=True)
            self.assertEqual(result['database']['effective_count'], 1)
            self.assertEqual(result['knowledgebase_commit'], 'revision')
            coverage = result['coverage']
            self.assertEqual(coverage['higher_patch_forges_not_decoded'], ['DataPC_patch_02.forge', 'DataPC_patch_05_MyPatrol.forge'])
            self.assertEqual(len(coverage['additional_forge_indexes']), 3)
            self.assertEqual(coverage['additional_forge_indexes'][0]['candidates'][0]['id'], '0x000000000000002a')
            self.assertFalse(result['database']['runtime_selection_verified'])
            self.assertEqual(before, {p.name: p.read_bytes() for p in game.iterdir()})
            self.assertNotIn(str(game), str(result))

    def test_upstream_walker_integration_when_available(self):
        # Run with PATROL_KB_TOOLS pointing at a separately reviewed checkout.
        import os
        import sys
        location = os.environ.get('PATROL_KB_TOOLS')
        if not location:
            self.skipTest('Separate upstream checkout not supplied')
        sys.path.insert(0, location)
        import data_inspect as di
        body = record(7, 'Patrol').payload
        name = b'Patrol'
        stream = struct.pack('<Iii', 99, len(body), len(name)) + name + b'\0' + body
        records, end = di.walk(stream)
        self.assertEqual(end, len(stream))
        self.assertEqual(analyze(records, [])['candidate_count'], 1)


if __name__ == '__main__':
    unittest.main()
