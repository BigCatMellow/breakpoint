"""Original, read-only patrol evidence analysis. No field semantics are inferred."""
from collections import defaultdict
import hashlib
import re
import struct

TYPES = {0xe2807e4e, 0xff90e7e7, 0x8423a7bd, 0xcde1265d,
         0x2ab28c78, 0xba69ebaa, 0x6fecb3a0}
NAMES = re.compile(r'patrol|spawn|squad|encounter|systemic|population|ingredient|'
                   r'traffic|crew|groundscheduled|aiteams|roadevents|regionlayout|entitygroup', re.I)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity(record):
    if len(record.payload) < 8:
        raise ValueError('Record payload shorter than ClassID: ' + record.name)
    value = struct.unpack_from('<Q', record.payload)[0]
    if not value:
        raise ValueError('Zero ClassID: ' + record.name)
    return value


def index(records, layer):
    result = {}
    for record in records:
        key = identity(record)
        if key in result:
            raise ValueError(f'Duplicate ClassID in {layer}: 0x{key:x}')
        result[key] = record
    return result


def metadata(record, layer):
    return {'id': f'0x{identity(record):016x}', 'type': f'0x{record.type_id:08x}',
            'name': record.name, 'layer': layer, 'size': len(record.payload),
            'sha256': digest(record.payload), 'header_sha256': digest(record.header)}


def differences(a, b):
    """Payload offsets, excluding identity; no original bytes are emitted."""
    return [i for i in range(8, max(len(a), len(b)))
            if a[i:i+1] != b[i:i+1]]


def analyze(base, patch):
    base = index(base, 'base')
    patch = index(patch, 'patch')
    for key in base.keys() & patch.keys():
        if base[key].type_id != patch[key].type_id:
            raise ValueError(f'Type changed across layers: 0x{key:x}')
    effective = base | patch
    seeds = {key for key, record in effective.items()
             if record.type_id in TYPES or NAMES.search(record.name)}
    layers = {key: 'patch' if key in patch else 'base' for key in effective}
    # All byte positions are checked because layouts/alignment are unknown.
    # This is a candidate cross-reference, never a decoded pointer/field.
    edges = []
    for key, record in effective.items():
        for offset in range(8, len(record.payload) - 7):
            target = struct.unpack_from('<Q', record.payload, offset)[0]
            if target in effective and (key in seeds or target in seeds):
                edges.append({'source': f'0x{key:016x}', 'payload_offset': offset,
                              'target': f'0x{target:016x}',
                              'preceded_by_0100': record.payload[offset-2:offset] == b'\x01\x00'})
    related = seeds | {int(e[k], 16) for e in edges for k in ('source', 'target')}
    groups = defaultdict(list)
    for key in sorted(seeds):
        record = effective[key]
        groups[(record.type_id, len(record.payload))].append(key)
    comparisons = []
    for (type_id, size), keys in sorted(groups.items()):
        # Compare each variant with one stable representative, avoiding quadratic output.
        for key in keys[1:]:
            a, b = effective[keys[0]], effective[key]
            offsets = differences(a.payload, b.payload)
            comparisons.append({'a': f'0x{keys[0]:016x}', 'b': f'0x{key:016x}',
                                'type': f'0x{type_id:08x}', 'size': size,
                                'changed_byte_count_excluding_identity': len(offsets),
                                'payload_offsets': offsets[:256],
                                'offsets_truncated': len(offsets) > 256})
    changes = []
    for key in sorted(patch):
        new = patch[key]
        old = base.get(key)
        if old is None or (old.payload, old.header, old.name) != (new.payload, new.header, new.name):
            changes.append({'id': f'0x{key:016x}', 'name': new.name,
                            'status': 'patch_only' if old is None else 'different',
                            'candidate': key in seeds,
                            'base_sha256': digest(old.payload) if old else None,
                            'patch_sha256': digest(new.payload)})
    return {'base_count': len(base), 'patch_count': len(patch),
            'effective_count': len(effective), 'candidate_count': len(seeds),
            'records': [dict(metadata(effective[k], layers[k]), candidate=k in seeds)
                        for k in sorted(related)],
            'candidate_reference_matches': edges,
            'same_type_same_size_comparisons': comparisons,
            'base_patch_differences': changes,
            'runtime_selection_verified': False,
            'interpretation': 'Byte matches are hypotheses; offsets exclude FileHeader. '
                'Effective means analytical base/patch union only. Missing patch records '
                'retain base candidates for research; this does not prove runtime inheritance. '
                'Archive entries override whole containers, not individual DB records. '
                'Base is not a verified clean baseline. '
                'Unresolved bytes are not classified as handles. No count field identified.'}


def compare_mod(base, patch, mod):
    """Compare a supplied mod DB to the analytical disk union, without attribution."""
    effective = index(base, 'base') | index(patch, 'patch')
    supplied = index(mod, 'mod')
    changes = []
    for key, new in sorted(supplied.items()):
        old = effective.get(key)
        if old is not None and old.type_id != new.type_id:
            raise ValueError(f'Mod changes record type: 0x{key:x}')
        if old is not None and (old.payload, old.header, old.name) == (new.payload, new.header, new.name):
            continue
        offsets = differences(old.payload, new.payload) if old else []
        changes.append({'id': f'0x{key:016x}', 'name': new.name,
                        'status': 'not_in_install' if old is None else 'different_from_install',
                        'installed_sha256': digest(old.payload) if old else None,
                        'mod_sha256': digest(new.payload),
                        'installed_size': len(old.payload) if old else None,
                        'mod_size': len(new.payload),
                        'header_changed': old.header != new.header if old else None,
                        'name_changed': old.name != new.name if old else None,
                        'changed_byte_count_excluding_identity': len(offsets) if old else None,
                        'payload_offsets': offsets[:256], 'offsets_truncated': len(offsets) > 256})
    return {'supplied_record_count': len(supplied), 'changes': changes,
            'runtime_selection_verified': False,
            'interpretation': 'Comparison to analytical base/patch disk union, not verified runtime state '
                'or necessarily vanilla. Missing patch records are retained for research only. '
                'Missing records in a partial mod DB are not removals. '
                'Matching bytes do not prove which mod was deployed.'}
