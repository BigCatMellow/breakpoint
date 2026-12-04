# Research agenda and acceptance evidence

This is a prioritized research queue, not approval for new mods or deployment. Follow AGENTS.md and recover the latest local state first.

| Priority | Question | Smallest useful evidence | Dependency |
| --- | --- | --- | --- |
| 0 | Can sightings be reproduced geographically? | Real Cape North calibration, fourth-anchor error, fixed-view live check | Local capture and landmark probe |
| 1 | Which formation actually spawned? | Source-config link or discriminating repeatable encounter observations, with hash and mode | Local gameplay / existing read-only diagnostics |
| 2 | Can marker acquisition and retag be distinguished? | Per-actor tag event identity and timestamps, visibility separated from native state | Local read-only interface research |
| 3 | Which soldier presets are in scope? | Type/size/slot validation and reverse owner counts for relevant regular roles | Local DB census |
| 4 | How do search and alert presets differ? | Same-type variant and owner maps, null comparison and clearly labeled hypotheses | Static research; later separately approved experiment |
| 5 | Can Linux package safely? | Source/license review, synthetic round-trip, collision and rollback evidence | Public source; scratch data, no install |

## Reusable evidence record

Record a short ID, question, date, build/API (DX11/Vulkan), source revision or artifact hash, exact record IDs/types/offset convention, observed relationship, evidence class, negative coverage/unknowns, competing explanations, next discriminating test and affected mod(s). Add an original summary to the relevant page and retain sanitized details in existing development notes. No duplicate raw reports or proprietary payloads.

## Working hypotheses to challenge

- Static reachability does not identify which ambient group was selected. Three soldiers after a five-slot patch could be an unmodified template, alternate mode, different encounter family or failed runtime selection.
- Shared UI Timer cannot be treated as a normal-marker lifetime setting: unrelated UI owners and sync-shot make a global modification unsafe.
- Actor references and world data may meet through an indirect selector. A failed literal-ID scan bounds only the scanned resources.
- A forge deployer can handle archive entries without understanding individual records; collision safety is a separate requirement.

## Completion gates

For patrols, follow the [original acceptance plan](../docs/patrol-investigation-01.md) and verify rollback. For markers, meet the [adapter contract](../src/markers/README.md) and demonstrate independent expiry and retag in solo PvE. For coordinate readout, satisfy the [map guide](../tools/map_coordinates/README.md). Each future substantive change needs independent review. No current local data was collected in this documentation pass.
