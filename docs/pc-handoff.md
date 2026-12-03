# Handoff to the gaming PC

Prepared 2026-12-03. Read the live repository and installation before relying on
this checkpoint. [Paste-ready starting prompt](pc-start-prompt.md).

The Windows continuation has now located the Steam installation and run both
collectors. Resume from the current [patrol development notes](patrol-development.md)
and [marker development notes](marker-development.md) for the findings and
remaining verification. The checklist below records the original handoff.

## What James needs to do

1. Boot **Windows** for direct archive collection. The current upstream reader needs
   the installed game's Windows Oodle DLL; Linux remains useful for source work and
   portable timer tests, but that collector has no native Linux decoder.
2. Open the repository in a coding session that actually has terminal/filesystem
   access to this PC. If GitHub alone is connected, the session may still be cloud-only.
3. Paste the starting prompt. The agent should locate paths and existing tools itself
   where possible, then explain only a concrete missing dependency or required action.

No need to launch the game, unpack archives or install anything before the agent
inspects the current state. Close the game, mod deployment and launcher updates
before a long collection run.

## Recover the repository first

Inspect the checkout's branch, remotes, working changes and latest `origin/main`.
Use current main as the source of truth; do not assume an earlier local commit ID
matches a connector-published commit with the same tree. Preserve uncommitted work
and local commits. Fast-forward only when safe, otherwise use a separate checkout
or worktree from the current remote without discarding existing work.

Historical checkpoints, all published on main before this handoff:

| Commit | What exists |
| --- | --- |
| `c1f7eb9` | Original read-only patrol collector |
| `8c0cd49` | Wider world-index discovery, packaging research and runtime-state warnings |
| `753e795` | Licensed GRB-DLSS reference snapshot, notices and integrity checker |
| `b997eaa` | Original portable C++17 marker timer core and offline tests |

These are history, not instructions to check out an old revision.

## Current state and read order

At the original handoff, no target game files had been inspected. The Windows
read-only inspection is now complete. No experimental installation or in-game
testing has occurred.

Read:

1. Root `AGENTS.md` and `README.md`.
2. [Patrol development state](patrol-development.md),
   [investigation 01](patrol-investigation-01.md) and
   [investigation 02](patrol-investigation-02.md).
3. [Patrol collector instructions](../tools/patrol_probe/README.md).
4. [Marker development state](marker-development.md), investigations
   [01](marker-investigation-01.md), [02](marker-investigation-02.md),
   [03](marker-investigation-03.md), [04](marker-investigation-04.md), and the
   [timer core/adapter contract](../src/markers/README.md).
5. [Reference shelf](../reference/README.md) for source provenance and reuse limits.

Patrols are the first integration priority: prove an active three-member ambient
foot group can become five without altering individual stats or patrol frequency.
Preserve other installed mods and smaller patrols. Do not start 3–8 variation yet.
Marker integration remains separate; the timer core does not reveal game events.

## First local session — terminal-first, read-only

| Action | Evidence to retain privately | Why it matters |
| --- | --- | --- |
| Confirm host/OS and accessible drives | Whether this process can actually read the PC's game files | Prevent another cloud-only inspection |
| Locate the installation from existing launcher metadata | Confirmed game directory, executable(s), Oodle DLL and forge names | Avoid guessing paths or searching unrelated personal folders |
| Identify the actual build | Executable product/file version and SHA-256; Steam/Ubisoft build metadata where available; DX11/Vulkan selection | Historical upstream versions are not evidence of this installation |
| Inventory installed tools and mods | Existing Python/Git/ATK, Vortex/other manager state, deployed files, `mods`/`grb_plugins` and known legal package locations | Installed packages do not prove deployment; inspect actual state |
| Read loader/config/logs as needed | Loader versions, active redirect roots/cache and additional patch archives | Disk DBs can be superseded at runtime |
| Check available disk space | Space for only the affected archive copies and scratch work | Avoid a blind full-install backup or disk exhaustion |
| Obtain/review a separate knowledgebase checkout | Exact commit and dirty state; tested interface is `6ab413bfe34e697f59ffa8bd30f44a1469262539` | Importing those Python modules executes their code |
| Run collector and inspect its JSON | Exit code, schema, archive hashes, candidates, matches, truncation/coverage warnings | Establish actual target evidence before selecting an edit |

A source checkout is distinct from installing software. If a necessary tool is
missing, explain which operation needs it and ask before installing. Do not modify
an existing dirty knowledgebase checkout to pin a revision; use a separate reviewed
checkout/worktree if needed. Do not download Nexus packages using someone else's
credentials; inspect legally obtained local packages when present.

## Collector recipe for the local agent

Use PowerShell from the **repository root**, with `$game` and `$kb` assigned to
confirmed local paths. Those paths belong in the local session, not in commits.
Verify Python 3.11+ and Git first. Python must be 64-bit to load the game's DLL.
The script performs read-only input access; report output is a separate local file.

```powershell
New-Item -ItemType Directory -Force private | Out-Null
```

```powershell
$p = 'tools/patrol_probe/collect.py'
```

```powershell
$out = 'private/patrol-report.json'
```

```powershell
py -3 $p $game $kb --index-all-forges | Out-File $out -Encoding utf8
```

Check the native process exit code immediately, before another native command:

```powershell
if ($LASTEXITCODE -ne 0) { throw 'Collector failed; inspect stderr' }
```

```powershell
$r = Get-Content -Raw $out | ConvertFrom-Json
```

```powershell
$r.database.candidate_count
```

The explicit encoding avoids PowerShell 5's default UTF-16 output. Its UTF-8 output
may contain a BOM; if Python later reads this file, use `encoding='utf-8-sig'`.
Do not treat an empty/partial redirected file or invalid JSON as a successful run.
These PowerShell instructions have been checked against the script's CLI, but have
not been executed on the target Windows installation.

Collection hashes all top-level forges and rehashes relevant inputs; it may take
several minutes. Do not interrupt solely because hashing has not printed progress.
Inspect `coverage`, including higher numbered patches and runtime-loader unknowns.
The `effective` fields are an analytical union, not a proven engine merge.

If a legally obtained unpacked Fear the Radio folder or DB container is available,
use `--mod-dir` and/or `--mod-data` as documented, with a new private report name.
Do not pass an individual extracted record to `--mod-data`. The collector does not
unpack archives, attribute every installed modification or decode world payloads.
For marker investigation, run `tools/marker_probe/probe.py` with the same confirmed
game/knowledgebase paths and the same output/exit-code/JSON precautions, using a
separate ignored private report.

## Follow the evidence into implementation

- Start with DBWildPatrolConfigSettings, actual incoming owners and outgoing
  references, same-type variants and existing larger templates. Compare legal
  Fear the Radio road/crew records as serializer leads, not proof of foot counts.
- If owners lead into world data, inspect indexed Bootstrap/systemic/encounter
  containers on copies. A world activation count is not a patrol member count.
- Establish both a verified-clean baseline (if available) and the current-modded
  state. Label provenance UNKNOWN where necessary; do not call base archives clean.
- Once an actual active field/list/template is established, develop a minimal edit
  on fresh copies. Preserve record identities, unrelated data and current mods.
- Make verified backups of affected current live archives outside the installation
  before any future deployment. ATK's old automatic backups are insufficient.
- Re-extract the scratch result, compare exact changes, prepare rollback and obtain
  independent review. Then request approval for the concrete live test package.

For marker integration, first test native data controls. If an adapter is needed,
verify acquisition/reacquisition, liveness/generation, session resets and per-actor
normal-marker visibility. The adapter must filter retired generations; the standalone
core does not know native liveness. Do not repurpose the DLSS renderer hooks or assume
its addresses/signatures identify enemies. Preserve sync-shot and recon rewards.

## Verification already completed, with limits

- 13 patrol and nine Python marker-probe tests passed offline. The patrol suite can
  exercise the separately reviewed upstream walker on synthetic input.
- The original timer core passed 54 checks normally and under ASan/UBSan. Leak
  detection was disabled because the cloud host's tracing prevents LeakSanitizer.
- All 20 copied reference files matched recorded hashes and notices; independent
  review passed the reference shelf, collector changes and standalone timer logic.

These results establish no Windows DLL loading, live archive correctness, actor
hook, successful five-soldier spawn, native marker expiry or runtime compatibility.
Use [the collector guide](../tools/patrol_probe/README.md) and
[the timer guide](../src/markers/README.md) for optional checks when tools exist;
do not install a compiler just to repeat Linux-only checks before inspecting data.

In-game patrol acceptance is in investigation 01: count distinct functioning
soldiers across the defined independent encounters, check navigation/combat/despawn,
untouched comparisons, performance, current mods and rollback. Physical gameplay
interaction is a named dependency; ask for the exact observation when needed.
Do not fabricate results or treat two adjacent groups as one five-person patrol.

## Session completion

Update development notes with build/mode/tool provenance, findings, unresolved
questions, tests and the next eligible action. Keep raw reports, extracts, binaries,
third-party packages, private paths and credentials uncommitted. Public evidence
should contain sanitized metadata and original findings only. Commit coherent
verified work and publish within the current session's authority; never force-push.
Do not stop merely because collection, a document or a commit is complete while
productive authorized implementation work remains.
