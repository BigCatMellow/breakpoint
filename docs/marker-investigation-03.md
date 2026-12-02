# Marker investigation 03 — narrow the data experiment

## Evidence, 2026-12-02

- Ubisoft [drone help](https://www.ubisoft.com/en-gb/help/ghost-recon-breakpoint/gameplay/article/using-drones-in-ghost-recon-breakpoint/000064827) distinguishes standard surveillance drone marking from sync-shot drones. [Intel grenade documentation](https://ghostrecon.fandom.com/wiki/Intel_Grenade) reports that temporary highlight ends while the ordinary marker remains when spotting is enabled. Ubisoft's [survival tips](https://news.ubisoft.com/en-us/article/5IY1i3398BPcn4wUZyoyxR/ghost-recon-breakpoint-beta-survival-tips) corroborate pulse highlighting, not the exact persistence claim.
- [Actor Replacer](https://www.nexusmods.com/ghostreconbreakpoint/mods/785) confirms via author description that replacing cloaking Seekers with non-cloaking NPCs removes the disappearance behavior; this is NOT evidence that the mod directly edits a renderer or a timer. Modification and asset reuse require author permission. Do not redistribute or reuse its assets.
- [Going Hunting](https://www.nexusmods.com/ghostreconbreakpoint/mods/1491) recommends a global HUD toggle, which is not equivalent to per-enemy expiration. [UI Widget Purge](https://www.nexusmods.com/ghostreconbreakpoint/mods/2152) reports removal of enemy intel widgets. Full pages for these latter two were inaccessible; search excerpts only.
- [Upstream soldier layout](https://github.com/dataterminals/grb-modding-knowledgebase/blob/main/docs/14-ai-and-npc-behaviour.md) documents 463-byte soldier configs: 13-byte header then 45 ten-byte tagged handles. [Mark config reference](https://github.com/dataterminals/grb-modding-knowledgebase/blob/main/reference/ai-db-records.md) documents 25-byte DBAIMarkConfig records. These are upstream observations, not independently measured on our target build.
- Upstream [db_patch.py](https://github.com/dataterminals/grb-modding-knowledgebase/blob/main/tools/db_patch.py) documents read-only folder synchronization and record comparison before repack. Repacking stale folders can silently undo other mods. ATK's default backup may predate the latest game update and installed mods. Do not rely on it for rollback.

## Updated probe

Schema 2 reports candidate comparisons across unique same-size marking configs, omitting the first eight identity bytes; it reports offsets of changed bytes, not their values. It also lists possible reference slots in 463-byte SC_TGT_ soldier records by resolving tagged handles to known marking config IDs. A matching handle is a candidate reference, not a field interpretation. Unexpected sizes and duplicate IDs among expected-size records are flagged, and those records are excluded from comparisons. Only expected-size soldier records with the named prefix are covered; drones, civilians, alternate layouts and other records are not covered by this reference analysis.

Run the same read-only command documented in investigation 01 from the repository root, using the updated checkout. No proprietary payloads are exported. Compare base and patch analyses separately; absence in the patch is not evidence of removal. Next inspect matched variants locally and determine field meaning by controlled comparison, then one reversible experiment on a backed-up scratch copy if justified.

## Acceptance gates

1. Establish actual data layout, target build, and installed mod state. Capture baseline tagging of A and B 20 seconds apart, plus sync-shot and recon rewards. Determine whether HUD dynamic vs always-on changes only presentation.
2. Compare Default / None / NoSyncShot and other configs; establish which fields affect eligibility vs duration, if any. Do not treat a plausible float as evidence.
3. Prefer per-enemy visibility expiration over clearing persistent identification if the native implementation supports it. Retag must renew visibility without granting repeated rewards; no reappearance of old expired markers. Preserve vanilla sync-shot, other indicators and mission behavior.
4. If data route exposes only eligibility, investigate native temporary-highlight/HUD assets before considering a runtime extension. No runtime interface has been demonstrated.
5. Only after evidence supports a specific edit, verify the one-record or one-widget diff, fresh backups of current live state, then user-approved solo PvE testing and rollback. No destructive action or local installation in this session.

## Verification and limitations

Four new synthetic unit tests for mark_config.py ran and passed locally (offsets, reference handling, duplicate/size guards, empty input). Repository clone failed due to DNS in this environment. Full probe integration and earlier regression suite still need execution; no Windows/Oodle or game validation. Independent review remains outstanding. No functional mod yet. Actual game report is the next blocking evidence.
