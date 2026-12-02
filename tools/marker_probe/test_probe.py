import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from probe import probe, DB_ID


class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.game = Path(self.tmp.name)
        (self.game / 'GRB.exe').write_bytes(b'synthetic executable')
        (self.game / 'DataPC.forge').write_bytes(b'synthetic forge')
        self.fi = NS(parse_forge_index=lambda path: (1, 1, [
            (DB_ID, 1, 'DBContainer'), (42, 2, 'HUD_EnemyMarker'),
            (43, 2, 'Unrelated')]))
        self.di = NS(Oodle=lambda path: None,
                     forge_lookup=lambda path, wanted: [(DB_ID, 'DB', b'blob')],
                     read_container_bytes=lambda data, oodle: (None, b'abc'),
                     walk=lambda files: ([NS(name='DBSpotting', type_id=7,
                                             payload=b'test')], 3))

    def test_candidates_and_missing_forges(self):
        result = probe(self.game, self.fi, self.di)
        row = result['forges'][0]
        self.assertEqual([c['id'] for c in row['candidates']], ['0x2a'])
        self.assertEqual(row['database']['candidates'][0]['name'], 'DBSpotting')
        self.assertFalse(result['forges'][1]['present'])
        self.assertEqual(len(result['exe_sha256']), 64)

    def test_incomplete_walk_rejected(self):
        self.di.walk = lambda files: ([], 2)
        with self.assertRaisesRegex(ValueError, 'incomplete database walk'):
            probe(self.game, self.fi, self.di)

    def test_duplicate_database_rejected(self):
        self.di.forge_lookup = lambda path, wanted: []
        with self.assertRaisesRegex(ValueError, 'exactly one database'):
            probe(self.game, self.fi, self.di)

    def test_missing_exe_rejected(self):
        (self.game / 'GRB.exe').unlink()
        with self.assertRaisesRegex(ValueError, 'GRB.exe not found'):
            probe(self.game, self.fi, self.di)


if __name__ == '__main__':
    unittest.main()
