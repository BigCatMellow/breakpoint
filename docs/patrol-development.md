# Expanded patrols — development state

2026-12-03. **Windows installation located. Patrol membership and runtime ownership are unresolved.**

## Windows continuation

- The local checkout was clean and matched GitHub main at `0d14267` before
  these notes. The terminal can read the actual Steam installation.
- Steam app `2231380` reports build `25349072` and state flags `4`.
  The manifest also has a nonzero `BytesToDownload` field. Its app staging
  directory was absent and no game, launcher, or mod-manager process was
  observed at inspection. Recheck input stability when collecting.
- Both game executables lack file and product version strings. SHA-256 for
  DX11 is `51569e67923b7f0090e5225dc3d64eb7229cbeac5292bd69ca85052b15959aa2`.
  SHA-256 for Vulkan is `ab6a37dbac9e9d4f653c91d23184064ec2b6e7951b354bf69cf9c84fab70c9fd`.
  The latest GRB Tweaks log records a Vulkan launch with Tweaks 0.1.9.
- Vortex 2.11.0 deployment manifests list Anvil Toolkit 1.3.7, AWO Azrael Hunt
  Reimagined 0.26.1, Fear the Audio 1.1, and GRB Tweaks 0.1.9 beta. The
  top-level `dinput8.dll` and a separate Fear the Audio DLL exist on disk.
  The inspected Tweaks config/log contained no forge redirect entries.
  Runtime precedence remains unverified. The visible Vortex download/staging
  inventory did not include Fear the Radio.
- There are 27 top-level forges, including the Windows Oodle reader's two
  gameplay DB inputs. No top-level numbered patch beyond 01 was observed.
  The two existing ATK world backups hash-match their current Bootstrap and
  Golem archives, which establishes equality only. Their clean provenance is
  unknown. About 605 GB was free at inspection.
- A read-only PowerShell index scan found gameplay DB entry `0x104634f921`
  in exactly two of the 27 top-level forges, `DataPC.forge` and
  `DataPC_patch_01.forge`. The two Bootstrap `BHPatrol` hits also appear
  in the base forge and match a family of glove resources with corresponding
  UI entries and texture maps. Drop these hits from the patrol membership
  search. This scan did not decompress DB or world payloads.
- Both collectors ran with an approved portable 64-bit Python 3.13.12 in
  ignored scratch space and the clean reader at
  `6ab413bfe34e697f59ffa8bd30f44a1469262539`. Both reports parsed. The patrol
  collector decoded 61,426 base and 61,462 patch records, found 2,530
  candidates and 13,320 candidate byte matches, and indexed the other 25
  forges. The collector rechecked all forge hashes. The clean baseline and
  runtime selection remain unverified.

### Concrete formation candidates

The patch DB has a direct byte-reference chain from
`DBWildPatrolConfigSettings` through `WPCS_PR_PMC_LE2_01_Soft` to two Cascade
patrol configurations. The settings contain the five-person candidate at
payload offset 1661 and the three-person candidate at offset 1721, among other
configuration references spaced 30 bytes apart. Each patrol configuration
has a formation reference at payload offset 15.

| Patrol configuration | Formation payload | Resolved NPC-descriptor slots |
| --- | --- | --- |
| `PC_PMC_CASC_[2RFLM]_[1RUSH]` | 131 bytes | Two `TGT_Rifleman_Marks1`, one `TGT_Rusher_Marks1` |
| `PC_PMC_CASC_[3RFLM]_[2RUSH]` | 197 bytes | Three `TGT_Rifleman_Marks1`, two `TGT_Rusher_Marks1` |

Descriptor references start at payload offset 30 and repeat every 33 bytes.
The compared settings, configurations and formations match their base
payloads. The three-person configuration has 15 non-root byte-reference
owners in the patch DB, so editing it directly would affect multiple settings.
The two configurations also differ at payload offsets 28–30 outside identity
and the formation reference. A substitution of the entire configuration could
change behavior governed by those bytes. One owner-slot replacement is the
candidate delivery route, contingent on identifying which setting supplies
the observed patrol and explaining those extra configuration differences.
No patch is ready for deployment.

The immediate gameplay dependency is a repeatable solo-PvE baseline outside a
base or scripted encounter. Record exact map location and route, Story or
Conquest, world options, and two riflemen plus one rusher if identifiable.
Record a smaller comparison patrol nearby. Use that observation to narrow
the owner settings before selecting an edit, then use investigation 01's
full encounter plan for acceptance. On-disk descriptor slots alone do not
establish active encounter selection or functioning soldiers.

### Cape North sighting

In solo Story mode, the player saw two riflemen and one breacher standing by
two motorcycles in Cape North, east of Thumb Cove and due east of the abandoned
site. Whether the group patrols on foot or rides the bikes remains unknown. The
installed DB resolves `TGT_Rusher_Marks1` to `DBUINPCConfig_Breacher`, so the
sighting matches the three-person candidate's role mix. Vehicle crews also
reference that same NPC descriptor. The Cape North province record references
DarkWood, but neither DarkWood forge index exposed an entry named for those
landmarks. The DB has separate wild-bike and military-bike spawn lists, with
no established link from either list to this encounter. The wild-bike list
has no non-root incoming byte match in the patch DB. The Trail EX and TX
traffic records have on-demand vehicle owners and no resolved NPC descriptors.
Keep this as a stationary sighting and use a separate group already walking
together away from vehicles to establish the roaming foot-patrol baseline.

The player also reported a rifleman and breacher northwest of Thumb Cove,
and two Wolf riflemen with a Stolas south of that pair. These are prospective
comparison encounters. The patch DB has several rifleman/breacher formations,
including a loot rifleman/breacher pair referenced by multiple wild-patrol
settings. The Wolf/drone sighting matches the descriptor mix of
`FC_HUNTER_[2RFLM]_[1DF]`, which is referenced by
`PC_HUNTER_[2RFLM]_[1DF]` and the `WPCS_WP_HUNTER_A` settings family.
Runtime selection remains unverified. Preserve both groups in any future test.

The player then observed two Wolf riflemen and a Wolf breacher on patrol in
the same area during solo Story play. Two formations referenced from the
`WPCS_WP_HUNTER_A/B` settings match this mix with different slot orders:
`FC_HUNTER_[2RFLM]_[1RUSH]` and `FC_HUNTER_[1RUSH]_[2RF]`. The first patrol
configuration has six wild-settings references and the second has seven.
A wedge formation with the same roles has no direct wild-settings byte match.
The only five-slot all-Hunter formation found uses Raid rifleman and rusher
descriptors. Keep the regular Story descriptors for any eventual expansion.
The same patrol was walking roughly parallel to Thumb Cove, west-northwest
of the bivouac. A breacher led until the group stopped and reversed; a
rifleman then led. Leading role therefore cannot distinguish the formation
variants from this sighting. The player's annotated map marks Thumb Cove
in orange and the patrol segment in blue. The blue segment runs southwest
to northeast just inland and northwest of the orange reference, immediately
south of the nearest black map marker. The image marks the observed segment
without identifying which endpoint was the turnaround. Use the blue segment
for repeatable gameplay checks. The annotation establishes a location for
testing, while the selecting settings owner remains unresolved. No patch
was prepared.

Read-only follow-up decoded the shared `TGT_WorldMap` entry in both
Bootstrap layers and 2,979 base plus 45 patch DarkWood cell/grid entries.
Neither decompressed section of the selected entries contained exact
little-endian ClassID matches for the two Wolf settings, the two candidate
patrol configurations or `DBWildPatrolConfigSettings`. This rules out those
literal IDs only in the scanned entries. Indirect selectors and other world
containers remain possible. The installed Tweaks log shows an on-demand
read-only object walker is available, with no evidence that it can tie a
live squad to its source configuration. Establish that capability or decode
the indirect world selector before choosing a scope-preserving edit.

The installed Tweaks binary's UI strings confirm that Object Walker follows
links from a captured root selected in a `Start from` dropdown. Its graph
view identifies engine types by vtable RVA and can log a selected object.
The log confirms the walker is read-only and on-demand. Static inspection
did not establish which roots the running build offers. With the patrol in
view, inspect the existing dropdown for a target, hovered actor, AI manager
or squad root. The configured Tweaks menu key is F11. A player-only set of
roots would leave the squad-to-configuration link unresolved.

### Offline five-slot formation study

Checked 174 formation payloads with one through six resolved slots. All
matched a 32-byte fixed contribution, a 33-byte slot stride, a little-endian
slot count at payload offset 13, and descriptor references at offset 30
plus the stride. Both regular Wolf formations and an existing five-slot
Wolf Raid formation had matching framing bytes and slot tags at corresponding
positions. Constructed two isolated payload studies from the complete
five-slot template in ignored scratch space. Each kept its regular target
formation identity and original three descriptor references in order, then
used the same regular rifleman and breacher descriptors in the two added
slots. Verified re-read bytes, count and descriptor resolution. Relative
positions and other opaque slot fields still come from the five-slot
template and need gameplay validation. These are standalone payloads, with
no archive wrapper or deployment. Replacing either shared formation in the
live DB would exceed the intended scope. A single verified selecting owner
and a scoped delivery path remain required.

### Offline registration and owner isolation

The live base and patch DB roots each have a 17-byte prefix and a counted
array of ten-byte entries. The little-endian count at offset 13 matches
77,606 base and 77,659 patch entries exactly. The formation and patrol
configuration IDs each form contiguous runs tagged `01 00`. The root
contains additional entries beyond the set of records resolved in the
container, so do not regenerate it from the record list.

An in-memory scope study inserted two registry entries next to their
originals, cloned the three-slot patrol configuration and connected that
clone to the five-slot formation study. It replaced only the candidate
`WPCS_WP_HUNTER_A` reference at payload offset 1943. A full payload comparison
verified that only its owner and the registry changed among existing records,
both shared originals were preserved, and the edited reference chain resolved
to five slots. The two new IDs were scratch placeholders checked against both
DB layers and the patch registry. This checks the record graph only.
The game may share a single owner slot across multiple encounters. Verify
the selecting owner and its scope, then validate game-compatible ID allocation
and container serialization on copies before preparing a deployment package.

### Scratch serialization round trip

The live patch DB's decompressed metadata starts with two bytes followed by
one 14-byte row per resource. For all 61,462 resources, each row's eight-byte
identity and four-byte framed size agree with the files stream in order.
The final two bytes are zero in every observed row. Serialized the isolated
owner study into private metadata and files sections and re-opened all
61,464 resources with the pinned reader. Verified exact section consumption,
every metadata identity and frame size, and byte-for-byte preservation of
all unrelated existing frames, including headers and names.

The block checksum is Adler-32 of stored bytes with an initial state of
zero. The earlier default-seed calculation failed. The corrected
calculation matched all 1,762 installed patch DB blocks and all 6,228
blocks across three Bootstrap samples, including 18 raw blocks. Wrapped
the unchanged baseline and edited sections into version-3 raw containers
in scratch space. Both round trips reproduced their sections and verified
every block checksum and boundary. The edited container re-opened as
61,464 records. It still uses placeholder IDs and has no forge wrapper.
Game-compatible ID allocation and evidence of selecting-owner scope
remain prerequisites for a reviewable live package.

### Compressed scratch forge and rollback

Confirmed that the metadata prefix is the resource count and corrected the
earlier scratch writer to emit 61,464. The pinned upstream Mermaid
SuperFast encoder with the installed Oodle DLL reproduced the live 13,908,044
byte DB container byte for byte. It then encoded and re-opened the edited
container, including its updated metadata count and 61,464 unique resource
IDs. The candidate IDs use the upstream proposed bit-46 tag on plain IDs.
Neither ID appeared in a census of 413,562 forge entries and 3,921,955
resource metadata rows across all 27 installed forges. The 54 entries without
readable resource metadata were forge sidecars (IDs 16 or 145). Collision
checks establish on-disk uniqueness, while runtime acceptance is untested.

Built a scratch copy of `DataPC_patch_01.forge` by preserving the live archive
and changing the target index row to point to the appended compressed
container. Re-opened all 2,409 index entries and confirmed only the DB index
row changed. Compared the entire original-length range outside that row
byte for byte, extracted the compressed DB back through the forge index,
and verified scratch rollback by restoring the row and truncating the
append. The reverted copy's full SHA-256 matches the current live source.
The archive and all scratch payloads stay private. No loader or game tested
the append-based scratch forge.

The two baseline Wolf settings resolve from the shared
`DBWildPatrolConfigSettings` record and have no other direct DB owners
outside registry metadata. The proposed A-slot edit can therefore still
affect multiple encounters selected by that global settings record. A
runtime diagnostic tying the marked patrol to a route-specific owner or
equivalent scope control is the remaining dependency. The scratch forge
exists for file-format verification and is not approved for deployment.

An expanded read-only scan decoded 7,104 selected world entries across the
Bootstrap and DarkWood base and patch layers. It found the Cape North
province ID in both `TGT_WorldMap` layers and in four DarkWood base cells.
It also found `IntelWorld_N01-I14_Thumb_Cove` in DarkWood base cell
`Cell46966_DataBlock`. A full resource walk confirmed that the Thumb Cove
match is an intel resource. The scan found no literal ID from the Wolf A/B,
Wolf/PMC, or episode-specific candidate settings. This ties the map anchor
to a cell and leaves the route's spawn owner unresolved.

## Approved scope expansion and reviewed scratch package

The user approved expanding both shared regular three-Wolf formations.
Every encounter using either formation is in scope for this prototype.
The Thumb Cove route is the primary gameplay check. The two-soldier
group and two Wolves with a Stolas remain comparison encounters.

Built a separate private candidate from the live `DataPC_patch_01.forge`.
The formation records retain their IDs, headers, names and original first
three NPC descriptors in order. Slots four and five use the same regular
rifleman and breacher descriptors. Slot positions and opaque slot fields
come from the complete existing five-Wolf formation template. The Raid
NPC descriptors are excluded. No registry, settings, patrol-selection or
NPC stat records changed.

Re-extracted both forges through the archive reader and ran a separate
comparison across 2,409 forge entries and 61,462 DB records. Only the target
DB entry and the two named formation payloads differ. The candidate is
845,696,198 bytes with SHA-256
`4efa8308e04280c7054bfe24e81551a69f159f20f2d3d5adc952d0c108debee9`.
The private rollback archive is a fresh, exact copy of the live source,
831,782,912 bytes with SHA-256
`754f960e5e7f89e136a7400ae494cbfc596f06162ba1efc1f3b029f9ecc98d75`.
Both remain outside Git.

The separate live-test action requires approval to replace only
`DataPC_patch_01.forge` while the game, updates and deployment tools are
idle. Verify the live source hash immediately before replacement and the
candidate hash immediately afterward. Test solo Story patrol counts,
movement, reversal, combat and despawn, the two comparison encounters,
normal encounter frequency and other mods. Restore the exact rollback
archive and verify its hash and baseline behavior. No live test has run.

The user then approved installing this package. Breakpoint and ATK were
closed and no Breakpoint Steam update staging directory was present. The
live source, candidate and rollback hashes matched the reviewed values.
Replaced only the named live forge via a staged atomic file replacement,
then verified the installed candidate and both original copies by SHA-256.
The player subsequently reported seeing five Wolves as described during
the live test. The game was running as `GRB_vulkan` and the installed
archive still matched the candidate SHA-256. The player subsequently
confirmed that the five Wolves patrolled normally. This establishes a
positive live spawn and normal patrol movement for the observed group.
Repeatability, a specific reversal or combat check, encounter frequency,
the original comparison groups and restored baseline behavior remain
unverified.

On a later visit the player did not find the earlier pair or the two Wolves
with a Stolas. They did see three soldiers on the beach beside a turreted
vehicle. The live DB has several vehicle and crew candidates; this sighting
does not identify the vehicle record or establish that the group is its
crew. Record it as an additional three-soldier encounter. The original
comparison groups remain unverified in gameplay.

## Coordinate display follow-up

The user requested a coordinate readout to pinpoint locations such as the
Thumb Cove route. Keep it an independent solo-PvE utility. The installed
Tweaks binary contains UI strings for world positions, waypoint capture
and waypoint teleport. These establish related features; they do not
establish a public read-only position API or a map projection. The patched
world-map container decoded through all 7,206 resources, including the
main `TGT_WorldMap` record, without identifying a verified geographic
reference system.

For the first version, use a read-only player-position source and a
calibrated Auroa grid in meters. Verify origin, axis orientation and scale
at separated landmarks. Prefer an optional readout on the tacmap and give
an explicit label to any later fictional latitude/longitude transform.
No runtime source or UI integration has been selected and no coordinate
feature has been installed.

## Parent outcome and gates

DONE means a selected ambient three-soldier foot patrol produces five functioning
soldiers, with unchanged individual attributes and encounter frequency, preserved
other mods, verified rollback, and independent review. Follow investigation 01's
10-encounter acceptance plan. Variable 3–8 sizes remain a later gate.

Authority: original tools, research, read-only inspection and reversible packages.
Installing software, deploying/repacking live archives and experimental game tests
require separate approval. No multiplayer or anti-cheat work.

## Earlier Linux session

- Recovered repository at `d0fe0c4`; read README and all three marker investigations.
- Reviewed upstream at `6ab413bfe34e697f59ffa8bd30f44a1469262539`.
- Available execution host is Linux; inspected workspace/mounted locations and found
  no GRB executable, forge files, Fear the Radio package or Windows game volume.
  Python and Git are available; ATK, Wine, .NET and PowerShell were not found on PATH.
  This says nothing about tools installed on the user's PC.
- User will resume installation inspection at home on their dual-boot PC.
- Existing nine marker tests pass on this host.

## Technical findings and limits

[Upstream data reader](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools/data_inspect.py)
returns records with separate `header` and `payload`; ClassID occupies payload
bytes 0–7. Container walks must consume every byte. Its Oodle reader loads the
game's Windows DLL, so direct compressed archive collection requires Windows.
Do not translate payload offsets into ATK file offsets by assuming a one-byte
header; extended headers exist.

[Upstream AI research, sections 5 and 10](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md)
reports resolved record references and replacement of existing reinforcement
schedules. That analysis covers a five-record Fear the Radio database module;
it does **not** establish how its road module increases vehicle patrols, nor how
ambient foot patrols are constructed. Local package comparison remains required.
Do not copy radio wave counts into a patrol record.

[The record catalog](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/ai-db-records.md)
provides type-based seeds, including the team type `0xba69ebaa`; candidate discovery
also searches names and incoming references from otherwise unrelated records.
Resolved byte matches are still hypotheses: embedded IDs, accidental matches and
unknown layouts can look like handles. No numeric 3-to-5 edit is justified yet.
No explicit upstream license file was found; upstream tools are linked and loaded
from a separately reviewed checkout, not redistributed.

## Original tools now available

[Collector instructions](../tools/patrol_probe/README.md). The collector:

- Hashes top-level game forges/executables/DLLs without writing to the install.
- Requires both base and patch gameplay DBs and rejects incomplete walks,
  duplicate IDs, zero/short IDs and cross-layer type changes.
- Builds an analytical record union by ClassID, retaining base-only candidates;
  runtime record inheritance is not established. Whole containers override at the
  archive layer. See [investigation 02](patrol-investigation-02.md).
- Reports type/name candidates, incoming/outgoing ClassID byte matches,
  same-type/same-size variant offsets and base/patch differences.
- Inventories explicitly supplied unpacked mod folders, and optionally compares
  supplied mod DB containers against the current effective install.
- Emits names, IDs, hashes and offsets, never proprietary payload bytes.

Coverage limitations: no PE product-version reader or launcher-build detection;
record those manually. Supplied packages do not prove installed-mod attribution.
No archive extraction/repacking, array decoding, patch generation or world-container
walk is implemented. Optional `--index-all-forges` searches additional archive indexes
for world/encounter leads and reports higher patch layers without decoding them. The top-level forge entry name inventory can identify further
world leads, but unnamed world data requires additional targeted inspection.
Matching base/patch payloads do not establish vanilla provenance. Game inputs are
hashed before/after collection, but this is not an atomic filesystem snapshot;
close the game and mod tools first.

## Evidence and verification

Synthetic test coverage includes layer precedence, inheritance, ID/type rejection,
reference offsets, unnamed type seeds, incoming references, identity exclusion,
header changes, resized diffs, privacy and symlink omission. A synthetic serialized
resource also passes through the actual upstream walker. This establishes offline
analysis behavior, not correctness on live game archives, Windows DLL loading,
mod compatibility or successful spawning. Independent read-only review passed with no blocking defects. It reproduced all
12 patrol tests and all nine marker tests, checked upstream interfaces and found
no game-input writes or payload exports. Its optional recommendation to defer the
final input rehash until after mod analysis was applied and retested. Review did
not cover Windows/Oodle execution, real archives or gameplay. Initial test-writing
errors (mock ordering and an expected changed offset) were corrected before the
passing run; they did not involve game files.

## Further offline research

### Broader patrol-count census

The [formation census](../tools/patrol_probe/formation_census.py) walks one
explicit gameplay DB and resolves formation slots to NPC descriptors. It
traces tagged links from the wild-patrol settings root through configuration
records to formations, and reports off-route incoming byte matches for review.
It reads the installed patch by default and can also inspect an explicit
archive copy. The installed patch and the exact pre-test backup each had
174 formations and 179 patrol-configuration records. The root references
46 distinct wild settings records, leading to 63 configuration records and
60 formations. These records establish on-disk routes. Which encounters
select them in each mode still needs gameplay verification.

| Formation type | Slots | Exact pre-test copy | Installed two-Wolf-formation test |
| --- | ---: | ---: | ---: |
| Human-only | 2 | 11 | 11 |
| Human-only | 3 | 21 | 19 |
| Human-only | 4 | 10 | 10 |
| Human-only | 5 | 8 | 10 |
| Human-only | 6 | 1 | 1 |
| Human and droid | 2–5 | 9 | 9 |

Only the two already-reviewed Wolf rows differ between those census reports.
The two source files matched their previously recorded hashes, and the
reader rehashed each after analysis.

Four still-three-member formations that contain only regular Sentinel
riflemen and breachers have routes from baseline Story settings:

- `FC_PMC_CASC_[2RFLM]_[1RUSH]`
- `FC_PMC_CLMN_[3RFLM]`
- `FC_PMC_LINE_[2RFLM]_[1RUSH]`
- `FC_PMC_CLMN_[2RFLM_[1RUSH]` (exact recorded spelling)

The Cascade target is the tightest next offline study. An existing Cascade
five-slot formation supplies three of the same rifleman descriptor and two
of the same breacher descriptor. A scoped scratch comparison should keep the
target identity, original descriptor order, and configuration references,
and should verify all unrelated records and exact rollback.

Broader coverage requires separate evidence for specialist, loot-carrier,
mixed drone, Raid, and Outcast groups. Existing three-human formations
include records with those traits. Four settings do not resolve from the
root through the observed slot layout. In particular, the root has two
slots pointing at `WPCS_TR_PMC_LE2_04_SuperStrong`; it has none pointing at
the similarly named `WPCS_WP_PMC_LE2_04_SuperStrong`. Some candidate
configuration records have additional incoming matches from those
unrooted settings, including the Cascade target. Preserve effects outside
the reviewed scope or document them in any future package review.
Larger counts for base garrisons, vehicle crews, reinforcements, and
mission waves need their own membership and activation evidence. This
census did not edit game files or alter global encounter frequency.

[Patrol investigation 02](patrol-investigation-02.md) records whole-container
compatibility, numbered-patch and loader delivery routes, road-crew comparisons,
and world-layout leads. [Marker investigation 04](marker-investigation-04.md)
records per-enemy HUD precedents and required event/lifecycle interfaces. These
findings do not validate game behavior.

## Next eligible work

1. On Windows, collect current installation hashes and DB report; record executable
   product version, launcher build, installed mod names/versions and tool versions.
2. Supply a legally obtained Fear the Radio package locally. Inventory it and compare
   its DB module; inspect road/crew resources separately with ATK on scratch copies.
3. Resolve selected candidates and incoming owners against active ambient encounters.
   If DB evidence leads outside this container, inspect corresponding world entries.
4. Establish a known clean comparison and current-modded backups, verify hashes.
5. Once semantics and active ownership are proved, implement the smallest data edit
   and deterministic patch validation on copies; independently review it.
6. Request approval only for the concrete test package's live installation. Obtain
   in-game observations and rollback evidence before calling the prototype working.

## Compatibility and rollback

No runtime dependency or mod manager selected; patrol expansion stays independent
of markers. No compatibility is claimed. Compare by ClassID, not filenames alone:
mods can edit different records in the same forge. Compare effective current state
against each legal mod package and a verified vanilla baseline; preserve all existing
unrelated records, headers and identities through any future repack.

No installation or rollback action is currently needed: tools only read inputs.
Before any future deployment, make fresh copies of every affected live archive
outside the install, record SHA-256 and verify copied hashes. Keep verified vanilla
and current-modded baselines separate. ATK's old automatic backups are insufficient.
After approved scratch repacking, re-extract and compare every record; reject extra
changes. A future rollback must restore the exact pre-test current-modded archives,
verify full hashes and reproduce baseline behavior. Game updates invalidate packages
and backups as test baselines; recollect and rebuild instead of forcing a mismatch.
