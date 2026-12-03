# Breakpoint development instructions

Read [README.md](README.md), then [the PC handoff](docs/pc-handoff.md).
Use MAPS_L for substantial work: recover live evidence, define the parent outcome,
perform the highest-value authorized action, verify and reconcile, then continue.
Repository instructions do not expand the human's authorization.

## Preserve the objective

- Patrol prototype: one existing three-soldier ambient foot group becomes five
  functioning soldiers. Preserve individual stats and encounter frequency. Keep
  smaller groups and other installed mods intact. Variable 3–8 comes later.
- Marker project: independent expiry and retag refresh, without auto-tagging,
  repeated recon rewards, sync-shot changes or unrelated HUD changes.
- Keep the modules independently installable. Solo PvE only.
- Read-only collectors and an offline timer core exist; no working game mod or
  in-game verification has been established. Recover newer evidence before acting.

## Authority boundaries

Read-only game/mod inspection, original tools, source research and reversible
scratch packages are authorized. Do not overwrite/repack live game archives,
change installed mod configurations, install software or deploy experimental
patches without specific approval. Prepare and review the concrete package first.
No anti-cheat circumvention or competitive multiplayer changes.

Use terminal operations by default; do not take over the user's mouse. If the
session cannot access the gaming PC's files, say so specifically. A desktop browser
session does not establish filesystem access. Do not request secrets or game assets
in chat when local inspection or a metadata report will suffice.

## Evidence and verification

- Names, type IDs, plausible values and community reports are leads, not semantics.
- Forge entries override whole containers. An analytical base/patch record union
  is not a verified runtime view. Inspect higher patches and loader redirects.
- Work on fresh copies. Preserve current-modded and verified-clean baselines
  separately. Hash logs are not backups; ATK's old backups may be stale.
- Never guess a count offset, append NPC bytes blindly, or replace global spawn
  budgets/density to simulate group membership.
- Run meaningful checks and obtain independent review for substantive changes.
  Do not call offline tests or a successful DLL load an in-game demonstration.
- Keep source snapshots unchanged; check their hashes and licenses before reuse.

## Repository hygiene and continuation

Keep private paths, reports, extracts, game binaries, credentials and third-party
mod archives out of commits. Store local evidence in ignored `private/` outside the
game directory. Licensed source references are explicitly documented under
`reference/`; that does not permit arbitrary asset redistribution.

Preserve existing local work; never reset/clean or force-push to recover a session.
Commit coherent verified changes; publish only within current session authority.
Continue until the parent outcome is done or a specific access/authority dependency
blocks further productive work. Record findings, failed assumptions, exact remaining
blockers and the next eligible action in the relevant development document.
