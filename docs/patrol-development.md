# Expanded patrols — development state

2026-12-03. **BLOCKED on target installation evidence; no playable mod.**

## Parent outcome and gates

DONE means a selected ambient three-soldier foot patrol produces five functioning
soldiers, with unchanged individual attributes and encounter frequency, preserved
other mods, verified rollback, and independent review. Follow investigation 01's
10-encounter acceptance plan. Variable 3–8 sizes remain a later gate.

Authority: original tools, research, read-only inspection and reversible packages.
Installing software, deploying/repacking live archives and experimental game tests
require separate approval. No multiplayer or anti-cheat work.

## Verified this session

- Recovered repository at `d0fe0c4`; read README and all three marker investigations.
- Reviewed upstream at `6ab413bfe34e697f59ffa8bd30f44a1469262539`.
- Available execution host is Linux; inspected workspace/mounted locations and found
  no GRB executable, forge files, Fear the Radio package or Windows game volume.
  Python and Git are available; ATK, Wine, .NET and PowerShell were not found on PATH.
  This says nothing about tools installed on the user's PC.
- User will resume installation inspection at home on their dual-boot PC.
- Existing nine marker tests pass on this host.

## Technical findings and limits

[Upstream data reader](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/data_inspect.py)
returns records with separate `header` and `payload`; ClassID occupies payload
bytes 0–7. Container walks must consume every byte. Its Oodle reader loads the
game's Windows DLL, so direct compressed archive collection requires Windows.
Do not translate payload offsets into ATK file offsets by assuming a one-byte
header; extended headers exist.

[Upstream AI research, sections 5 and 10](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md)
reports resolved record references and replacement of existing reinforcement
schedules. That analysis covers a five-record Fear the Radio database module;
it does **not** establish how its road module increases vehicle patrols, nor how
ambient foot patrols are constructed. Local package comparison remains required.
Do not copy radio wave counts into a patrol record.

[The record catalog](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/ai-db-records.md)
provides type-based seeds, including the team type `0xba69ebaa`; candidate discovery
also searches names and incoming references from otherwise unrelated records.
Resolved byte matches are still hypotheses: embedded IDs, accidental matches and
unknown layouts can look like handles. No numeric 3-to-5 edit is justified yet.
No explicit upstream license file was found; upstream tools are linked and loaded
from a separately reviewed checkout, not redistributed.

## Original tools now available

[Collector instructions](../tools/patrol_probe/README.md). The collector:

- Hashes top-level game forges/executables/DLLs without writing to the install.
- Requires both base and patch gameplay DBs and rejects incomplete walks,
  duplicate IDs, zero/short IDs and cross-layer type changes.
- Builds an analytical record union by ClassID, retaining base-only candidates;
  runtime record inheritance is not established. Whole containers override at the
  archive layer. See [investigation 02](patrol-investigation-02.md).
- Reports type/name candidates, incoming/outgoing ClassID byte matches,
  same-type/same-size variant offsets and base/patch differences.
- Inventories explicitly supplied unpacked mod folders, and optionally compares
  supplied mod DB containers against the current effective install.
- Emits names, IDs, hashes and offsets, never proprietary payload bytes.

Coverage limitations: no PE product-version reader or launcher-build detection;
record those manually. Supplied packages do not prove installed-mod attribution.
No archive extraction/repacking, array decoding, patch generation or world-container
walk is implemented. Optional `--index-all-forges` searches additional archive indexes
for world/encounter leads and reports higher patch layers without decoding them. The top-level forge entry name inventory can identify further
world leads, but unnamed world data requires additional targeted inspection.
Matching base/patch payloads do not establish vanilla provenance. Game inputs are
hashed before/after collection, but this is not an atomic filesystem snapshot;
close the game and mod tools first.

## Evidence and verification

Synthetic test coverage includes layer precedence, inheritance, ID/type rejection,
reference offsets, unnamed type seeds, incoming references, identity exclusion,
header changes, resized diffs, privacy and symlink omission. A synthetic serialized
resource also passes through the actual upstream walker. This establishes offline
analysis behavior, not correctness on live game archives, Windows DLL loading,
mod compatibility or successful spawning. Independent read-only review passed with no blocking defects. It reproduced all
12 patrol tests and all nine marker tests, checked upstream interfaces and found
no game-input writes or payload exports. Its optional recommendation to defer the
final input rehash until after mod analysis was applied and retested. Review did
not cover Windows/Oodle execution, real archives or gameplay. Initial test-writing
errors (mock ordering and an expected changed offset) were corrected before the
passing run; they did not involve game files.

## Further offline research

[Patrol investigation 02](patrol-investigation-02.md) records whole-container
compatibility, numbered-patch and loader delivery routes, road-crew comparisons,
and world-layout leads. [Marker investigation 04](marker-investigation-04.md)
records per-enemy HUD precedents and required event/lifecycle interfaces. These
findings do not validate game behavior.

## Next eligible work

1. On Windows, collect current installation hashes and DB report; record executable
   product version, launcher build, installed mod names/versions and tool versions.
2. Supply a legally obtained Fear the Radio package locally. Inventory it and compare
   its DB module; inspect road/crew resources separately with ATK on scratch copies.
3. Resolve selected candidates and incoming owners against active ambient encounters.
   If DB evidence leads outside this container, inspect corresponding world entries.
4. Establish a known clean comparison and current-modded backups, verify hashes.
5. Once semantics and active ownership are proved, implement the smallest data edit
   and deterministic patch validation on copies; independently review it.
6. Request approval only for the concrete test package's live installation. Obtain
   in-game observations and rollback evidence before calling the prototype working.

## Compatibility and rollback

No runtime dependency or mod manager selected; patrol expansion stays independent
of markers. No compatibility is claimed. Compare by ClassID, not filenames alone:
mods can edit different records in the same forge. Compare effective current state
against each legal mod package and a verified vanilla baseline; preserve all existing
unrelated records, headers and identities through any future repack.

No installation or rollback action is currently needed: tools only read inputs.
Before any future deployment, make fresh copies of every affected live archive
outside the install, record SHA-256 and verify copied hashes. Keep verified vanilla
and current-modded baselines separate. ATK's old automatic backups are insufficient.
After approved scratch repacking, re-extract and compare every record; reject extra
changes. A future rollback must restore the exact pre-test current-modded archives,
verify full hashes and reproduce baseline behavior. Game updates invalidate packages
and backups as test baselines; recollect and rebuild instead of forcing a mismatch.
