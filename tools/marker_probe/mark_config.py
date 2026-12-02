"""Summarize marking configs without exporting proprietary payload bytes."""
from collections import Counter
from itertools import combinations

MARK_TYPE = 0x77C0E5D4


def summarize_mark_configs(records):
    configs = [r for r in records if r.type_id == MARK_TYPE]
    valid = [r for r in configs if len(r.payload) == 25]
    ids = Counter(int.from_bytes(r.payload[:8], 'little') for r in valid)
    usable = {int.from_bytes(r.payload[:8], 'little'): r for r in valid
              if ids[int.from_bytes(r.payload[:8], 'little')] == 1}
    comparisons = []
    for a, b in combinations(usable.values(), 2):
        comparisons.append({'a': a.name, 'b': b.name,
                            'changed_body_offsets': [i for i in range(8, 25)
                                                     if a.payload[i] != b.payload[i]]})
    refs = []
    for r in records:
        if not r.name.startswith('SC_TGT_') or len(r.payload) != 463:
            continue
        for i in range(13, 463, 10):
            if r.payload[i:i+2] != b'\x01\x00':
                continue
            target = int.from_bytes(r.payload[i+2:i+10], 'little')
            if target in usable:
                refs.append({'soldier': r.name, 'offset': i+2,
                             'config': usable[target].name})
    return {'config_count': len(configs),
            'unexpected_sizes': [{'name': r.name, 'size': len(r.payload)}
                                 for r in configs if len(r.payload) != 25],
            'duplicate_class_id_count': sum(n > 1 for n in ids.values()),
            'comparisons': comparisons, 'soldier_references': refs}
