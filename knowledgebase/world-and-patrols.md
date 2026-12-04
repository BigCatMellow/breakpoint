# World selection, formations and coordinates

## Evidence map

LOCAL STATIC: DBWildPatrolConfigSettings -> WPCS_* settings -> PC_* patrol configuration -> FC_* formation -> TGT_* NPC descriptors. In the recorded patch census there were 174 formations and 179 patrol configurations; the root reached 46 distinct settings, 63 configurations and 60 formations. This proves a static selection graph, not which route chooses a particular configuration. A configuration's formation reference was observed at payload offset 15. Formation payload framing: 32 + 33*N bytes, little-endian count at offset 13, first descriptor reference at 30 then stride 33 (174 formations checked). Donor geometry and remaining slot fields are opaque. Do not append bytes or edit global density.

The Wolf prototype modifies two shared regular formations (approved scope includes all encounters using them); five Wolves observed near Thumb Cove. The Cascade Sentinel candidate retains original descriptor order and adds one regular rifleman and one regular breacher using a five-slot donor. Its configuration is referenced by 14 root-reachable wild settings and one additional off-root byte match.

## Reconcile status

[Broader patrol study](../docs/patrol-broadening.md) records the reviewed Sentinel candidate **installed**, not just scratch-built as the baseline README states. Installed candidate matched its reviewed hash after the player encountered two groups of three. Their locations and formation IDs were not recorded. That observation does not prove the modified formation failed or spawned; other templates remain three-member. Wolf repeatability, Sentinel attribution, comparative encounters and live rollback remain pending. Recheck hashes before another local operation.

Four regular Sentinel three-member candidates were originally identified: Cascade, three-rifleman column, line rifleman/breacher and another column rifleman/breacher. Only the Cascade candidate is in the Sentinel test; do not expand all four merely because two groups of three appeared.

## World and map

LOCAL STATIC: selected Bootstrap and DarkWood world scans found Cape North province references and an intel resource in Cell46966_DataBlock, but no literal IDs for the candidate Wolf/PMC/episode settings across 7,104 selected entries. This is a bounded negative result, not proof the world has no indirect selector. Thumb Cove intel is not the bivouac icon anchor. Seven Cape North bivouac portals resolve to finite rigid transforms. Verify map identity and axis orientation before interpreting the coordinates.

The [fixed-view overlay](../tools/map_coordinates/README.md) passed synthetic affine calibration and image checks. Three noncollinear landmarks fit; a fourth independently checks. Pan, zoom or viewport change invalidates the fit. The readout is game-grid meters, not geographic degrees. Use measured controls and record residual error and view fingerprint.

## Next discriminating evidence

1. Calibrate Cape North real capture; validate fourth anchor and live display.
2. Log a repeatable foot-patrol route, Story/Conquest and world settings, coordinates/uncertainty, roles, count, movement, nearby vehicles and separate comparison groups.
3. Determine whether the existing read-only Tweaks object walker exposes squad/actor roots. Only a verified link to the source configuration establishes attribution; otherwise use controlled observations on separately reviewed packages.
4. Follow the existing 10-encounter acceptance plan, including frequency, combat, despawn, other mods and rollback. No additional edits or live installs approved here.

Sources: [development notes](../docs/patrol-development.md), [broader study](../docs/patrol-broadening.md), [formation builder](../tools/patrol_probe/formation-study.md), [investigation 01](../docs/patrol-investigation-01.md).
