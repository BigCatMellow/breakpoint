"""Verify the pinned reference shelf without importing or running third-party code."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def verify(root=ROOT):
    shelf = root / 'reference' / 'vendor'
    manifest = shelf / 'manifest.json'
    data = json.loads(manifest.read_text(encoding='utf-8'))
    if data.get('schema') != 1 or not data.get('files'):
        raise ValueError('Missing or unsupported reference manifest')
    seen = set()
    for row in data['files']:
        rel = Path(row['path'])
        if rel.is_absolute() or '..' in rel.parts or rel.as_posix() in seen:
            raise ValueError('Unsafe or duplicate manifest path')
        path = root / rel
        if not path.resolve().is_relative_to(shelf.resolve()) or path.is_symlink():
            raise ValueError('Reference escapes shelf or is a symlink: ' + str(rel))
        if any(p.is_symlink() for p in path.parents if p != root):
            raise ValueError('Symlinked reference ancestor: ' + str(rel))
        seen.add(rel.as_posix())
        content = path.read_bytes()
        sha256 = hashlib.sha256(content).hexdigest()
        blob = hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest()
        if (sha256, blob, len(content)) != (row['sha256'], row['git_blob_sha1'], row['size']):
            raise ValueError('Reference content changed: ' + str(rel))
        if len(row['upstream_commit']) != 40 or not row['license']:
            raise ValueError('Incomplete provenance: ' + str(rel))
    actual = {p.relative_to(root).as_posix() for p in shelf.rglob('*')
              if p.is_file() and p != manifest}
    if actual != seen:
        raise ValueError('Unlisted or missing reference files: ' + str(sorted(actual ^ seen)))
    for name in ('LICENSE', 'LICENSE-DejaVu.txt'):
        if 'reference/vendor/grb-dlss/' + name not in seen:
            raise ValueError('Required notice absent: ' + name)
    return len(seen)


if __name__ == '__main__':
    try:
        count = verify()
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f'Reference verification failed: {error}')
    print(f'Verified {count} pinned reference files; third-party code was not executed.')
