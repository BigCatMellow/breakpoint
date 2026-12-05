# Vortex companion — diagnostic prototype

Status: read-only prototype, not a Vortex extension or working installer.
Scope: solo PvE. Vortex remains the download/profile interface; the companion
should replace manual archive work, not establish a competing mod library.

## Run the initial diagnostic

On Windows, locate the Vortex staging folder in Settings > Mods. Select the
specific extracted directories belonging to the desired mod variants; do not
pass the entire staging folder as one mod. The scanner never executes files,
extracts packages, launches the game, or writes anything. Close deployment tools
while scanning. Python 3.11+ is required; do not install it without approval.

From the repository root, with $mod1 and $mod2 set to actual staging directories:

```powershell
py -3 tools/vortex_companion/scan.py $mod1 $mod2
```

Add all six selected directories to the invocation for the real investigation.
Capture the JSON privately, not in the repository. Exit 2 may represent a useful
review-required report (or a usage error; check for valid JSON). Exit 0 means
candidate layouts were found, NOT that installation is possible.

- Conventional numbered .data entries immediately beneath a DataPC*.forge
  directory are candidates, including inside wrapper directories.
- A same-archive, case-insensitive name match ignoring the numeric ordinal
  is a possible conflict, not a verified resource collision. Identical bytes
  are also flagged; different names may still share an embedded resource ID.
- Whole forges, nested containers, grbmod, binaries, unextracted archives and
  unknown formats are explicit issues, not silently discarded.
- Documentation is only a filename-extension hint. Choices, dependencies,
  runtime redirects, actual entry IDs and archive validity are not checked.
  A package without candidates is not supported by this prototype.
- Explicit root selection is not automatic Vortex enabled-state or load-order
  discovery. Do not deploy based on this output.

Run offline tests:

```powershell
py -3 -m unittest discover -s tools/vortex_companion -v
```

Seven synthetic checks passed in Linux Python 3.13.5 on 2026-12-05.
They cover candidates, collisions, identical bytes, archive isolation,
unsupported layouts, links and overlapping roots. Windows and actual package
validation and independent review are outstanding.

## Backend research — revised decision

The [Vortex extension](https://www.nexusmods.com/site/mods/972?tab=description)
describes ATK's lack of CLI as the reason for manual repack. The new
[headless ATK wrapper](https://github.com/dataterminals/grb-modding-knowledgebase/blob/f5ce594c3040e9cd552c57bd2cce8a387e94824a/tools/atk_repack.py)
directly invokes ATK 1.3.1 on scratch copies. Its
[2026-12-03 test notes](https://github.com/dataterminals/grb-modding-knowledgebase/blob/f5ce594c3040e9cd552c57bd2cce8a387e94824a/meta/notes-harness-repack.md)
report successful headless unpack/repack, verified byte agreement with the
GUI when timestamp/path/order are controlled, and guardrails against writing
into the install. This is upstream-reported, not reproduced here. It needs
a reviewed local checkout, Python, pythonnet, .NET 9, ATK and installed Oodle
DLL for real archives. No upstream code is copied: no root license was visible
at the pinned revision. Review permissions before redistribution.

[Anvil Organizer](https://github.com/Marc1326/Anvil-Organizer) is a second
reference. Its GPL-3.0 native writer currently uses Linux O_TMPFILE and
related filesystem primitives; the deployer assumes /proc and its own profile
layout. Do not import it as a Windows solution or copy GPL code without
addressing licensing. It provides useful design precedent for rebuild from
pristine baseline, staged validation and rollback.

## Next eligible local work

1. Inspect existing Vortex version, game extension, staging and deployment
   configuration read-only, then inventory the six selected mods. Collect
   actual reasons for rejected packages; do not assume they are corrupt.
   Record chosen variants, dependencies, loader requirements and manual mods.
2. Review the pinned external ATK wrapper and dependencies; check which are
   already installed. Run its synthetic selftest only after review. Copy
   relevant current-modded and independently verified clean archives into
   separate private directories. Hash before/after; never presume ATK's
   automatic backup is clean or current.
3. Implement a scratch-only orchestration adapter for one actual package.
   Invoke the reviewed backend with explicit argument arrays, a private
   run-dir, bounded execution, exit code and JSON ok/in_sync validation.
   Unpack the scratch baseline, map payloads by embedded outer ClassID and
   archive, not ordinal or filename alone. Preserve original entry metadata
   and sidecars as required; don't silently flatten nested containers or
   accept duplicate IDs. Explicitly resolve alternate variants and collisions.
   Repack, independently re-extract, compare all IDs, types and bytes with
   the planned changes, and reject missing/unplanned entries. Rehash inputs.
   A successful subprocess is insufficient. Require review before deployment.
4. Extend to multiple selected mods, including disabling and re-enabling,
   deterministic rebuild from verified baseline, and preserve unmanaged
   existing patrol/other mods. Detect game updates and out-of-band modifications.
   Test interrupted builds and restoration on scratch files.
5. Only after proven scratch builds, investigate Vortex's supported extension
   API and actual installed extension; use a companion tool or deployment hook
   without two tools writing the same archive. Do not replace the existing
   extension or auto-deploy until a concrete reviewed package is approved.

Target acceptance: select six real mods in Vortex; report a specific reason
for each unsupported package or conflict; build the supported set with no
manual repack; verify enable/disable, dependencies, archive and game behavior,
preservation of existing mods and restoration. Unknown formats stay visible;
universal compatibility is not promised. The initial scanner alone does not
meet this target.

Current blocker: this session has GitHub and a Linux test environment, not
the Windows staging directories, actual selected mods, ATK installation or
game archives. Local execution and independent review remain required.
No live install, current mods or default branch changed.
