# Read-only patrol collector

Discovery tooling, **not an installable patrol mod**. Python 3.11+ and Git required.
Do not install missing software without approval. Direct forge inspection requires
Windows, the legally installed game's `oo2core_7_win64.dll`, and a separately reviewed
[knowledgebase checkout](https://github.com/dataterminals/grb-modding-knowledgebase).
Tested upstream interface: `6ab413bfe34e697f59ffa8bd30f44a1469262539`.
No third-party code/assets are bundled. Reading installed archives needs no ATK
extraction or game launch. The game directory is explicitly supplied, never guessed.

Close the game, launcher updates and mod deployment tools before collecting. This
can take several minutes because all top-level forges are hashed, and the four
required inputs are hashed again. Keep the report private and outside the install.
Do not commit reports or assets. No game/product version is inferred from hashes;
record executable Properties → Details, launcher build, game mode/world parameters,
installed mod names/versions and ATK version separately.

PowerShell, from the Breakpoint repository root (substitute actual local paths):

```powershell
$game = 'D:\Games\Ghost Recon Breakpoint'
```

```powershell
$kb = 'D:\Projects\grb-modding-knowledgebase'
```

```powershell
py -3 tools/patrol_probe/collect.py $game $kb > patrol-report.json
```

Check the command exit code separately:

```powershell
$LASTEXITCODE
```

Only use the report if exit code is zero and it parses as JSON. A failure can leave
an empty redirected output file; it is not evidence of a successful inspection.
If Python/Git is unavailable, stop and report that dependency rather than installing.
Review the supplied upstream checkout first: importing Python modules executes them.
Its commit and dirty state are recorded; changes require review before relying on it.

Optional: inventory a legally obtained, already unpacked Fear the Radio folder
(the tool does not unpack archives or download packages):

```powershell
$mod = 'D:\ModResearch\FearTheRadio'
```

```powershell
py -3 tools/patrol_probe/collect.py $game $kb --mod-dir $mod > patrol-report-mod.json
```

Optional: set `$db` to a legally obtained mod DBContainer `.data` scratch copy and
compare it to the analytical base/patch disk union (not verified runtime state or vanilla):

```powershell
py -3 tools/patrol_probe/collect.py $game $kb --mod-data $db > patrol-report-db.json
```

Both options are repeatable. Relative filenames, sizes and hashes are emitted;
package presence does not prove installation. Unknown resources, package formats,
road module assets and individual ATK record files are inventoried but not decoded
as DB containers. Never point `--mod-data` at a single extracted record.

Interpretation:

- `database.records`: candidate and directly related records, with analytical layer.
- `candidate_reference_matches`: all byte-aligned ID matches involving candidates;
  includes payload offset and whether `01 00` precedes it, without treating that
  tag or match as proof of pointer semantics. First eight identity bytes excluded.
- `same_type_same_size_comparisons`: each variant compared with one deterministic
  representative. Only identity is ignored; embedded IDs remain differences.
- `base_patch_differences`: changed/new patch records, not mod attribution.
- `mod_database_comparisons`: supplied module diffs and candidate references using
  the supplied module as a hypothetical analysis layer. This is analysis, not deployment.

The `effective` fields refer to an analytical union for candidate discovery, not a
verified runtime view. A patch archive overrides whole containers; records absent
from its DB are not proven to inherit from base. Runtime redirects and higher
patches may supersede the two decoded archives.

Optional broader world/encounter discovery (indexes only):

```powershell
py -3 tools/patrol_probe/collect.py $game $kb --index-all-forges > patrol-report-world.json
```

`coverage.additional_forge_indexes` reports names, IDs and types from other top-level
forges. `higher_patch_forges_not_decoded` flags numbered patches beyond 01; inspect
these separately before choosing the live container. No world payloads are decoded.
Additional indexed archives are rehashed at the end; close tools/updates first.

Offsets are payload-relative and exclude FileHeader; long headers exist. Variant
and mod changed-offset lists are capped at 256, with a truncation flag and total.
No scalar values are decoded and no patrol count is inferred. Missing resources
outside the DB are not labeled dangling references: they may be valid external IDs.
Hash logs establish identity, not a backup. Follow the backup, test and rollback gates
in [development state](../../docs/patrol-development.md) before any future patch.

## Formation census

`formation_census.py` inspects the patched gameplay DB by default. Pass
`--archive` to analyze an explicit backup from the same game build.

```powershell
py -3 -B tools/patrol_probe/formation_census.py $game $kb |
    Out-File private/formation-census.json -Encoding utf8
```

The report counts declared formation slots in the observed layouts and
attempts to resolve each slot to a human, droid, or other descriptor.
Rooted routes follow the installed wild-patrol settings root through
candidate settings/configuration links. `baseline_story_settings_leads`
is a narrower name-based grouping for review. Other incoming byte matches
are recorded separately because a shared formation can affect additional
encounters. The census excludes the administrative DB registry from
incoming-owner reports. Results cover the selected DB on disk. They do
not establish runtime encounter selection or a game-wide unit count.

## Offline checks

Run from the repository root:

```bash
python3 -m unittest discover -s tools/patrol_probe -v
```

For optional actual-upstream parser integration, set `PATROL_KB_TOOLS` to that
checkout's `tools` directory before running. Without it, that test is skipped.
Synthetic tests do not establish Windows or live game compatibility.
