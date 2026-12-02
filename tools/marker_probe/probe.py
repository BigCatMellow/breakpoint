"""Read-only candidate inventory using upstream GRB knowledgebase tools."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

DB_ID = 0x104634F921
from mark_config import MARK_TYPE, summarize_mark_configs
FORGES = ('DataPC.forge', 'DataPC_patch_01.forge',
          'DataPC_extra.forge', 'DataPC_extra_patch_01.forge')
PATTERN = re.compile(r'mark|spot|tagging|tagged|sonar|intel.?grenade|surveillance|'
                     r'identif|recon|binocular|sync.?shot|hud|nameplate', re.I)


def probe(game, fi, di):
    result = {'schema': 2, 'exe_sha256': None, 'forges': []}
    exe = game / 'GRB.exe'
    if not exe.is_file():
        raise ValueError('GRB.exe not found in specified game directory')
    with exe.open('rb') as f:
        result['exe_sha256'] = hashlib.file_digest(f, 'sha256').hexdigest()
    oodle = di.Oodle(str(game / 'oo2core_7_win64.dll'))
    for name in FORGES:
        path = game / name
        row = {'forge': name, 'present': path.is_file()}
        result['forges'].append(row)
        if not row['present']:
            continue
        version, _, entries = fi.parse_forge_index(str(path))
        row.update(version=version, entry_count=len(entries), candidates=[
            {'id': f'0x{fid:x}', 'type': f'0x{typ:x}', 'name': label}
            for fid, typ, label in entries if PATTERN.search(label)])
        if not any(fid == DB_ID for fid, _, _ in entries):
            row['database'] = {'present': False}
            continue
        matches = list(di.forge_lookup(str(path), [str(DB_ID)]))
        if len(matches) != 1:
            raise ValueError(f'{name}: expected exactly one database entry')
        _, _, data = matches[0]
        _, files = di.read_container_bytes(data, oodle)
        records, end = di.walk(files)
        if end != len(files):
            raise ValueError(f'{name}: incomplete database walk ({end}/{len(files)})')
        row['database'] = {'present': True, 'record_count': len(records),
                           'candidates': [
            {'name': r.name, 'type': f'0x{r.type_id:x}', 'size': len(r.payload),
             'sha256': hashlib.sha256(r.payload).hexdigest()}
            for r in records if r.type_id == MARK_TYPE or PATTERN.search(r.name)]}
        row['database']['mark_config_analysis'] = summarize_mark_configs(records)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('game', type=Path)
    parser.add_argument('knowledgebase', type=Path)
    args = parser.parse_args()
    if not (args.knowledgebase / 'tools' / 'data_inspect.py').is_file():
        parser.error('Specify the root of the reviewed GRB knowledgebase checkout')
    sys.path.insert(0, str(args.knowledgebase.resolve() / 'tools'))
    import forge_inspect as fi
    import data_inspect as di
    print(json.dumps(probe(args.game.resolve(), fi, di), indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()
