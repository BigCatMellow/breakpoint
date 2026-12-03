"""Read-only game/mod inventory and patrol DB discovery; JSON goes to stdout."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
from analyze import NAMES, analyze, compare_mod, index

DB_ID = 0x104634F921


def file_info(path, root):
    before = path.stat()
    with path.open('rb') as stream:
        sha = hashlib.file_digest(stream, 'sha256').hexdigest()
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError('File changed while hashing: ' + path.name)
    return {'file': path.relative_to(root).as_posix(), 'size': after.st_size, 'sha256': sha}


def inventory(root):
    # Explicit roots only; do not follow symlinks into other locations.
    root = root.resolve()
    result = []
    for path in sorted(root.rglob('*')):
        if path.is_file():
            # Reject symlinked files and ancestors.
            relative = path.relative_to(root)
            if any((root / Path(*relative.parts[:i])).is_symlink()
                   for i in range(1, len(relative.parts) + 1)):
                continue
            result.append(file_info(path, root))
    return result


def read_db(path, fi, di, oodle):
    _, _, entries = fi.parse_forge_index(str(path))
    if sum(fid == DB_ID for fid, _, _ in entries) != 1:
        raise ValueError(path.name + ': expected exactly one gameplay database entry')
    matches = list(di.forge_lookup(str(path), [str(DB_ID)]))
    if len(matches) != 1:
        raise ValueError(path.name + ': ambiguous gameplay database lookup')
    _, files = di.read_container_bytes(matches[0][2], oodle)
    records, end = di.walk(files)
    if end != len(files):
        raise ValueError(path.name + ': incomplete database walk')
    return records, entries


def collect(game, kb, mod_dirs=(), mod_data=(), index_all_forges=False):
    game, kb = game.resolve(), kb.resolve()
    required = ['GRB.exe', 'oo2core_7_win64.dll', 'DataPC.forge', 'DataPC_patch_01.forge']
    for name in required:
        if not (game / name).is_file():
            raise ValueError('Missing required game file: ' + name)
    for name in ['forge_inspect.py', 'data_inspect.py']:
        if not (kb / 'tools' / name).is_file():
            raise ValueError('Missing knowledgebase tool: ' + name)
    revision = subprocess.check_output(['git', '-C', str(kb), 'rev-parse', 'HEAD'], text=True).strip()
    dirty = bool(subprocess.check_output(['git', '-C', str(kb), 'status', '--porcelain'], text=True).strip())
    sys.path.insert(0, str(kb / 'tools'))
    fi = importlib.import_module('forge_inspect')
    di = importlib.import_module('data_inspect')
    # Windows DLL is loaded from the explicitly supplied game installation only.
    oodle = di.Oodle(str(game / 'oo2core_7_win64.dll'))
    if not oodle.ok:
        raise ValueError('Game Oodle DLL could not load; use 64-bit Windows Python')
    game_files = [file_info(p, game) for p in sorted(game.iterdir())
                  if p.is_file() and p.suffix.lower() in ('.forge', '.exe', '.dll')]
    base, base_entries = read_db(game / 'DataPC.forge', fi, di, oodle)
    patch, patch_entries = read_db(game / 'DataPC_patch_01.forge', fi, di, oodle)
    comparisons = []
    for i, path in enumerate(mod_data):
        before = file_info(path, path.parent)
        _, files = di.read_container(str(path), oodle)
        records, end = di.walk(files)
        if end != len(files):
            raise ValueError('Incomplete supplied mod database')
        if before != file_info(path, path.parent):
            raise ValueError('Supplied mod database changed during collection')
        comparisons.append({'label': f'mod-db-{i+1}', 'input': before,
                            'comparison': compare_mod(base, patch, records),
                            'candidate_analysis': analyze(list((index(base, 'base') | index(patch, 'patch')).values()), records)})
    other_indexes = []
    if index_all_forges:
        for row in game_files:
            name = row['file']
            if not name.lower().endswith('.forge') or name in required:
                continue
            _, _, entries = fi.parse_forge_index(str(game / name))
            other_indexes.append({'forge': name, 'entry_count': len(entries),
                                  'candidates': [
                {'id': f'0x{fid:016x}', 'type': f'0x{typ:08x}', 'name': label}
                for fid, typ, label in entries if NAMES.search(label)]})
    higher_patches = [r['file'] for r in game_files
                      if (match := re.search(r'_patch_(\d+)[^/\\]*\.forge$', r['file'], re.I))
                      and int(match.group(1)) > 1]
    result = {'schema': 1, 'purpose': 'discovery_only_not_a_mod',
            'host': platform.system(), 'python': platform.python_version(),
            'knowledgebase_commit': revision, 'knowledgebase_dirty': dirty,
            'game_build': 'UNKNOWN: record executable product version and launcher build separately',
            'clean_baseline': 'UNVERIFIED', 'game_files': game_files,
            'coverage': {'decoded_forges': ['DataPC.forge', 'DataPC_patch_01.forge'],
                         'additional_forge_indexes': other_indexes,
                         'higher_patch_forges_not_decoded': higher_patches,
                         'runtime_loader_state': 'UNKNOWN: disk hashes exclude runtime redirects'},
            'supplied_mod_roots': [{'label': f'mod-{i+1}', 'files': inventory(root)}
                                   for i, root in enumerate(mod_dirs)],
            'installed_mod_attribution': 'UNKNOWN: supplied packages do not prove deployment',
            'forge_candidate_entries': {label: [
                {'id': f'0x{fid:016x}', 'type': f'0x{typ:08x}', 'name': name}
                for fid, typ, name in entries if NAMES.search(name)]
                for label, entries in [('base', base_entries), ('patch', patch_entries)]},
            'mod_database_comparisons': comparisons,
            'database': analyze(base, patch)}
    # Detect updates/mod deployment during collection. Hash relevant inputs again.
    for row in game_files:
        relevant = row['file'] in required or (
            index_all_forges and row['file'].lower().endswith('.forge'))
        if relevant and file_info(game / row['file'], game) != row:
            raise ValueError('Game inputs changed during collection')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('game', type=Path)
    parser.add_argument('knowledgebase', type=Path)
    parser.add_argument('--mod-dir', type=Path, action='append', default=[],
                        help='Legally obtained unpacked mod folder; repeatable; metadata only')
    parser.add_argument('--mod-data', type=Path, action='append', default=[],
                        help='Legally obtained DBContainer .data copy; repeatable')
    parser.add_argument('--index-all-forges', action='store_true',
                        help='Also search top-level forge indexes for world/encounter leads; no extra payload decoding')
    args = parser.parse_args()
    try:
        for root in args.mod_dir:
            if not root.is_dir():
                raise ValueError('Mod folder does not exist')
        result = collect(args.game, args.knowledgebase, args.mod_dir, args.mod_data, args.index_all_forges)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        parser.exit(1, f'Collection failed; no complete report produced: {error}\n')
    print(json.dumps(result, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()
