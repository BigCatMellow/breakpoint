# Identification, presentation and actor lifecycle

LOCAL STATIC: six 25-byte DBAIMarkConfig variants. NoSyncShot and AutoMarked differ from Default at offsets 14 and 15 respectively, and combined variant differs at both. Eligibility is better supported than duration. DBFloatStatDescriptor_TimeToBecomeMarkedByDrone is referenced by SensorHack; a tag-drone stat/filter exists but neither demonstrates display lifetime.

## UI graph

| Resource / relationship | Evidence |
| --- | --- |
| Enemy HUD loader -> container -> graph | LOCAL STATIC; pre-mark, detection state, NPC feedback, sync-shot and value tweener dependencies |
| ValueTweener -> Timer / Animator | LOCAL STATIC; shared across unrelated widgets, not marker-only expiry |
| FeedbackIconNpcEnemy | Common object reached by distinct HUD, tacmap and minimap widgets; also SyncShotInfo |
| UpdateInfo / FeedbackIconController | Generic shared dependencies (13 / 141 supported owners respectively) |
| NpcMarker | Only supported owner found was raid boss marker, not normal infantry |

Counts are static dependency tables, not runtime instances. Unsupported trailer layouts are separate; absence in supported scans does not rule out hidden bindings. Existing Timer and generic controller are poor modification targets because of broad fan-out. No resolved drone retag event or per-actor visibility binding.

## Required interface boundary

Native identification is distinct from presentation. A per-actor expiry gate must preserve native recon rewards, sync-shot, lifecycle and map/minimap policy. A persistent identified flag cannot prove a new retag event. Actor identity must include session/generation or equivalent stable semantics and retired events must be rejected by the adapter.

LOCAL OFFLINE: original C++17 timer core passed 54 checks, including an independent prior review; it does not implement a native adapter. No timed-marker package installed.

AUTHOR REPORTED: Redactive demonstrates custom per-enemy HUD selection; Plugin Loader provides DLL loading, not a supported marker API. Fear the Audio demonstrates a different direction of sound perception. These are leads, not selected dependencies. Do not copy their packages or infer renderer hooks from the GRB-DLSS reference. See [marker development](../docs/marker-development.md), [interface requirements](../docs/marker-investigation-04.md), [timer contract](../src/markers/README.md).

## Discriminating test

In a future approved local diagnostic, tag A, then B, allow A to expire while B remains, retag A, test independent HUD/map/minimap and sync-shot, recon rewards, death/despawn and session resets. Establish event and visibility source before implementing the adapter. Prefer native data controls if verified. Pause semantics and final duration remain open. No runtime hooks or changes introduced by this document.
