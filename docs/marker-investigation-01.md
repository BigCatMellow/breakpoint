# Temporary enemy markers: investigation 01

2026-12-02 — development probe; not an installable mod.

## Evidence

- The [GRB knowledgebase overview](https://github.com/dataterminals/grb-modding-knowledgebase) documents the forge archive and patch-override model.
- Its [gameplay database research](https://github.com/dataterminals/grb-modding-knowledgebase/blob/main/docs/14-ai-and-npc-behaviour.md) identifies archive entry 0x104634F921 in DataPC.forge and DataPC_patch_01.forge, including UI-related records. This is a documented search surface, not proof of a marker lifetime field. The database records are generally not decoded into editable XML by ATK.
- [UI Widget Purge](https://www.nexusmods.com/ghostreconbreakpoint/mods/2152?tab=description) documents editing DataPC_extra.forge UI layouts while retaining markers. [Going Hunting](https://www.nexusmods.com/ghostreconbreakpoint/mods/1491) describes a visual marker modification and a HUD-toggle workaround, not independent timers.
- [Priler's GRB Tweaks](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032) and [Plugin Loader](https://www.nexusmods.com/ghostreconbreakpoint/mods/2213) provide evidence of runtime extensibility. No marker-specific API, compatible source license or expiry implementation has been verified; no dependency selected.
- Targeted public searches did not find a confirmed Breakpoint timed-marker mod. This is not an exhaustive catalog search. Third-party packages have not been downloaded or inspected. Some Nexus pages were inaccessible in full.

## Read-only probe

The original probe.py calls the upstream knowledgebase's forge_inspect.parse_forge_index, data_inspect.forge_lookup, read_container_bytes and walk; interfaces were inspected in upstream source on 2026-12-02. It reports executable SHA-256, archive index counts, candidate resource names/IDs and candidate database names/type IDs/sizes/payload hashes. It does not output raw payloads, patch files, alter the game or access process memory. Name matches are leads only; opaque or differently named records can be missed. Initial coverage is four named main/gameplay/UI archives, not all game assets. Missing archives are reported explicitly.

### Run on Windows

Requirements: Python 3.11+ (64-bit), the installed GRB game including its own Oodle DLL, and a separately cloned, reviewed copy of the [upstream knowledgebase](https://github.com/dataterminals/grb-modding-knowledgebase). Record the upstream checkout commit alongside the report. Do not copy proprietary binaries or extracted records into GitHub.

Open PowerShell in this repository. Substitute your actual directories.

```powershell
$game = 'D:\Games\Ghost Recon Breakpoint'
```

```powershell
$kb = 'D:\Projects\grb-modding-knowledgebase'
```

```powershell
py -3 tools/marker_probe/probe.py $game $kb > marker-report.json
```

Keep the report outside the game directory; review it and share it privately with the developer. If the command fails, send the error instead. Do not repack archives or install plugins at this stage. For tests, from tools/marker_probe run python -m unittest -v.

## Verification

Four synthetic tests passed locally on 2026-12-02: candidate filtering, missing archive reporting, rejecting an incomplete database walk, rejecting missing/ambiguous DB entries, and rejecting a missing executable (the first test covers two assertions of behavior). These tests use mocked upstream parsers and synthetic files; no live forge, Oodle, Windows or game test has run. Independent review is outstanding.

## Next decision

1. Obtain the probe output and game build; compare base and patch records and identify candidates by type and actual ID.
2. Confirm vanilla behavior with automatic detection perks and teammates disabled for the controlled baseline; record drone tag persistence, staggered tags, retagging and sync-shot.
3. If evidence supports an expiry parameter, isolate one reversible data change in a scratch copy. Do not infer an offset merely from a plausible numeric value. Otherwise inspect marker-specific UI layouts or an appropriate documented extension interface.
4. Require a one-enemy expiration demonstration before generalizing. Then verify independent timers, configurable duration (provisional 60 seconds), refresh on re-identification, cleanup on death/despawn and mission reset, and unchanged sync-shot. Keep all work scoped to solo PvE and preserve the player's existing HUD settings and mods.

Current blocker: no access to the actual installed build or its resource inventory in this session. No functional game modification exists yet.
