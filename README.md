# Ghost Recon Breakpoint — Mod Development

This repository tracks original Vanilla+ mod development for Ghost Recon Breakpoint. The first project is temporary enemy identification markers; patrol expansion is a separate research track.

## Continuing on the gaming PC

Start with [the PC handoff](docs/pc-handoff.md) and its
[paste-ready prompt](docs/pc-start-prompt.md). Repository-wide instructions are in
[AGENTS.md](AGENTS.md).

## First mod: Temporary Enemy Markers

**Goal:** Preserve the usefulness of drone reconnaissance without permanently revealing every identified enemy.

### Intended behavior

- An enemy identified by the drone receives the normal identification marker.
- Each marker expires independently after a configurable duration (60 seconds is a provisional starting value, not a final design decision).
- Re-identifying an enemy refreshes that enemy's timer.
- Untagged enemies do not gain markers automatically.
- Sync-shot markers and unrelated HUD behavior remain unchanged.
- Gradual fading is optional; reliable expiration is the minimum viable feature.

Target: solo PvE. No competitive multiplayer functionality or anti-cheat circumvention is in scope.

## Development status

**Development — standalone C++17 timer core and read-only probes.** Inspection of Steam build `25349072` identified the enemy-marker HUD graph, its shared timer and its separate sync-shot dependencies. The per-actor visibility control and drone retag event remain unresolved. The timer core passed 54 offline checks. No timed-marker package has been installed. See the [timer core and adapter contract](src/markers/README.md) and [current marker findings](docs/marker-development.md).

## Research leads

These are candidates from the initial discussion, not verified dependencies or permission to redistribute their contents.

| Lead | Question to investigate |
| --- | --- |
| [GRB Modding Knowledgebase](https://github.com/dataterminals/grb-modding-knowledgebase) | What tools, formats, and documented interfaces are available? |
| [Going Hunting Drone Marker Mod](https://www.nexusmods.com/ghostreconbreakpoint/mods/1491) | Which marker assets are modified, and are they presentation-only? |
| [Priler's GRB Tweaks](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032) | Is an appropriate documented gameplay extension interface available? |
| [Plugin Loader](https://www.nexusmods.com/ghostreconbreakpoint/mods/2213) | Is there a supported plugin interface compatible with the installed build? |
| [Actor Replacer](https://www.nexusmods.com/ghostreconbreakpoint/mods/785) | Does the reported cloaking-related marker behavior offer useful evidence about marker visibility? |

The reported disappearance of cloaked enemy markers does not establish that the same mechanism can be reused for timed expiration.

## Roadmap

- [ ] Verify existing mods, source availability, licenses, and whether a timed-marker mod already exists.
- [ ] Identify the installed game build and reproduce vanilla tagging behavior.
- [ ] Investigate data/configuration parameters first; then HUD assets; consider supported runtime extensions only if necessary.
- [ ] Demonstrate expiration of one tagged enemy without affecting other enemies or sync-shot.
- [ ] Implement independent timers, refresh behavior, and configurable duration.
- [ ] Test multiple enemies, re-tagging, enemy death/despawn, drone exit, mission transitions, and disabled-mod behavior.
- [ ] Verify installation and rollback on the target game build; document compatibility and known limitations.

## Second mod: Expanded infantry patrols

**Goal:** Increase the size of selected roaming enemy foot patrols from three to five soldiers as a first prototype, with variable groups of 5–8 as a later target. Retain smaller encounters and vanilla individual enemy attributes.

**Status:** The reviewed solo-Story prototype was installed after approval. It expands two shared regular Wolf formations. The player observed five Wolves spawn and patrol normally near Thumb Cove. Repeatability, encounter frequency, comparison groups and live rollback still need verification. See the [development notes](docs/patrol-development.md) and [collector instructions](tools/patrol_probe/README.md).

The [broader patrol study](docs/patrol-broadening.md) records installation of the reviewed Sentinel expansion retaining the Wolf changes. Two three-person squads were observed afterward; their formation identities and locations are unknown. This does not establish whether the edited Sentinel formation was selected. Gameplay acceptance and live rollback remain pending.

- [x] Research delivery routes, world-level leads and runtime-interface limits; see [patrol investigation 02](docs/patrol-investigation-02.md).
- [ ] Identify active ambient foot-patrol group records on the installed build.
- [ ] Demonstrate a reversible 3-to-5 change in solo PvE.
- [ ] Verify navigation, group membership, performance, other mods and rollback.
- [ ] Investigate variable patrol sizes after the initial prototype passes.

## Tacmap coordinate readout

**Current priority.** Record repeatable patrol locations from the tacmap.
The first in-game calibration will use Cape North bivouacs and report
Auroa grid coordinates in meters. Latitude and longitude in degrees still
need a defined map projection.

The [coordinate tools](tools/map_coordinates/README.md) include a Windows
fixed-view overlay prototype and a read-only bivouac anchor probe. The
overlay passed offline image checks. It still needs a measured in-game
calibration and a live check.

## Repository conventions

Keep research findings, reproducible evidence, original source code, tests, and installation documentation here as they become available. Clearly distinguish observed behavior from hypotheses. Record game/tool versions for tests and do not label a mod working until it has been tested in-game.

Do not commit game binaries, extracted proprietary assets, third-party mod packages, credentials, or personal machine paths. Link to upstream sources and honor their licenses and permissions. No local installation changes are authorized merely by creating this repository.

## Game-systems knowledgebase

The [technical knowledgebase](knowledgebase/README.md) maps the engine data, encounter selection, actor presets, HUD relationships and research agenda. It separates static evidence, player observations and unresolved runtime behavior; the development logs remain the source of truth for mod progress.

## Development references

See the [reference shelf](reference/README.md) for a pinned GRB-DLSS source snapshot,
file hashes, licenses, a source-reading guide and links to other research resources.
The copied source is for reference only; no runtime dependency or game change is added.
