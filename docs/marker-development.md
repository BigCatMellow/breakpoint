# Temporary markers — current development state

2026-12-03. **Standalone behavior core implemented; game integration blocked.**

## Windows installation evidence

The read-only marker probe decoded the Steam build `25349072` gameplay DBs
with the installed Oodle DLL. Base and patch each contain six
`DBAIMarkConfig` records of the expected size, 15 pairwise comparisons and
237 soldier-reference candidates. The two extra archives do not contain
the target DB entry. The latest Tweaks log records Vulkan. Discovery still
needs evidence of per-actor normal-marker visibility and a distinct retag
event. No marker adapter or in-game test was run. Installation details are
in the [patrol development notes](patrol-development.md).

The six 25-byte marking-rule variants have identical comparison results in
base and patch. Relative to `Default`, the named `NoSyncShot` variant differs
only at payload offset 14 and `AutoMarked` only at offset 15. The combined
variant differs at both. This makes eligibility and auto-marking stronger
interpretations than a lifetime control for those bytes.

`DBFloatStatDescriptor_TimeToBecomeMarkedByDrone` has a reference from
`DBPerk_30_SensorHack`. The 30-second drone-marking stat condition references
`DBEventFilter_Tag_Drone`, with no non-registry incoming byte match found in
the patch DB. Neither establishes a display lifetime. The drone, binocular
and eye billboard variants resolve to distinct scaling references and share
the human billboard type. No incoming DB reference to
`HumanBillboardConfig_MarkDrone` resolved outside the registry. Trace its
consumer outside the DB or establish a supported per-actor renderer and
retag event before preparing a marker package.

### HUD asset path on the installed build

Scanned 7,142 UI-related entries across the extra base and patch forges.
In `DataPC_extra.forge` the HUD loader references the main enemy-marker
container, which references the inner container and its marker graph.
The marker graph references a pre-mark node, detection state, NPC feedback,
a value tweener and separate sync-shot nodes. The sync-shot marker texture
also has a separate incoming reference from the mission-objective UI.
No scanned payload directly referenced either of the human billboard
configuration IDs or the drone-tag stat/filter IDs. These observations
identify concrete presentation assets and distinguish some children, but
they do not establish how visibility is driven or whether the graph exposes
an individual tag-acquired event. Modifying the shared enemy-marker root
would risk changing sync-shot and pre-mark feedback. Trace the normal
identified-marker branch and its data binding before attempting a HUD edit.

The read-only [Phoenix dependency probe](../tools/marker_probe/widget_graph.py)
uses the observed body length, GUID and tagged dependency table rather than
searching the opaque widget body for incidental ID matches. On the installed
forges it reached 81 nodes at depth three, parsed 43 dependency tables and
reported 38 unsupported layouts. The enemy-marker widget's table links to
both `SyncShotMarker` and `ValueTweener`. The tweener links to an invisible
image, a `Timer` component and an `Animator` component. The timer has a
613-byte body and no dependency entries. This is concrete evidence of
existing timer/animation components in the graph. It does not establish
which events drive them, whether they run per actor, or whether they can
hide the normal marker while allowing retagging. The dependency table
does not decode the graph's event wiring. Do not edit a numeric literal in
the timer component based on its name or apparent value.

Run with the same confirmed paths as the gameplay probe:

```powershell
python tools/marker_probe/widget_graph.py $game $kb --depth 3
```

The tool reports names, identifiers, sizes and supported dependency edges.
Keep the resulting report private. It only reads the two UI forges and
does not map or modify game-process memory.

A reverse scan across 4,975 Phoenix resources in both UI layers found
118 trailer references to this timer and 443 to the tweener, including
tacmap, tooltips, crosshair and unrelated HUD assets. Counts include any
base/patch copies and are dependency byte matches, not runtime instances.
This rules out treating either shared object as the enemy marker's lifetime
setting. The normal NPC marker widget lists detection state and archetype
alongside the tweener. The enemy feedback object separately links to a
sync-shot info object and a feedback controller. That controller lists
`UpdateInfo`, display type, distance, out-of-view and accessibility
dependencies. The tacmap has a separate feedback game context and
container. The runtime provider behind `UpdateInfo` and the drone
tag/retag event are still unverified. A read-only ASCII name check of the
installed Vulkan executable exposed no matching acquisition or marker
binding symbols.

The next pass resolved `UpdateInfo` as a Phoenix game object with no
outgoing archive dependency matches. Both the enemy HUD and the tacmap
feedback icon use the same generic feedback controller. The separate
sync-shot info object links tag ID, state and type. The generic controller
and its `UpdateInfo` object therefore remain insufficient to identify a
normal-marker-only or drone-retag binding. A live per-actor event and
visibility source are still required before any timed-marker install.

### Solo HUD, tacmap, and minimap boundary

An incoming-edge scan now checks the supported trailers of the effective
base/patch UI index. It scanned 4,916 Phoenix resources and parsed 4,019
dependency tables. These are static asset counts. The probe reports
matching bytes from unsupported trailers separately, where present.

| Asset | Confirmed owners in the supported tables | Relevance |
| --- | ---: | --- |
| `UpdateInfo` | 13 | Includes province display, generic buttons, attachments, inventory and mission pins. |
| `FeedbackIconController` | 141 | Shared by unrelated HUD and map feedback. |
| `FeedbackIconNpcEnemy` | 11 | Common data object reached by enemy feedback on HUD, tacmap and minimap. It also links to `SyncShotInfo`. |
| `NpcMarker` | 1 | Owner is the raid boss marker. Its generic name alone does not nominate it as the regular infantry marker. |

The standard HUD, tacmap enemy marker and minimap enemy marker resolve to
separate presentation widgets. Both map widgets point to the common enemy
feedback object and `DetectionState`. The minimap also carries a separate
enemy-interaction widget. This provides a concrete boundary for a later
visibility implementation and an acceptance matrix. An integration must
check the normal enemy marker independently on all three surfaces, plus
sync-shot through the shared data object. The tables provide no evidence of
drone-tag timestamps, reacquisition callbacks or per-actor lifecycle.

Example diagnostics for the shared controller and the three presentation
widgets:

```powershell
python tools/marker_probe/widget_graph.py $game $kb --owners --root 0x183a002c2a1
python tools/marker_probe/widget_graph.py $game $kb --depth 0 --root 0x1b053b2ad94 --root 0x1baf589da5e --root 0x183a0059778
```

## Done condition

A drone-tagged enemy's normal marker expires independently; retagging refreshes it.
No automatic tagging, duplicate recon rewards, sync-shot changes, stale-actor marks
or unintended map/minimap leaks. A reviewed reversible package must pass actual
solo-PvE testing and rollback before the mod is called working. No such package
exists yet.

## Work completed without game access

Original [C++17 timer core](../src/markers/timed_markers.hpp) and its
[adapter contract](../src/markers/README.md). It separates time/identity bookkeeping
from any game adapter. Initial Linux execution passes 54 checks across six
scenarios; AddressSanitizer/UndefinedBehaviorSanitizer also passed with leak
detection disabled because this host cannot run LeakSanitizer under tracing.
These are offline behavior checks, not gameplay observations.

The actor identity/session contract is deliberately strict because pointer reuse
and delayed callbacks could otherwise associate a timer with the wrong enemy.
Expired entries remain suppressed until cleanup. Capacity overflow preserves
vanilla behavior for new actors and explicitly reports the limit. Disabling restores
vanilla policy and discards timers. No HUD hook, reward/identification mutation,
actor enumeration, installed mod change or game modification was made. Independent
review passed the standalone logic and reproduced both 54-check runs. It clarified
that a future adapter must filter retired-generation events: the core isolates
generations but has no native liveness registry. The contract now states this
explicitly.

## What the copied source contributes

The pinned [GRB-DLSS reference](../reference/README.md) exposes proxy entry-point,
logging/config and DX11 overlay patterns. Direct reads of `dllmain.cpp`, `common.h`
and overlay sections confirm these are source-level infrastructure examples.
They do not reveal a drone-acquisition event, stable enemy identities or native
marker renderer. A renderer hook alone cannot implement the requested feature.

No third-party implementation was adapted into the core. Do not adopt the reference
DLL bootstrap or render-scale hooks as a marker integration: its initialization,
threading, signatures, engine state and rendering responsibilities are specific to
that mod and require separate review. Keep licensed snapshots unchanged.

## Remaining integration work

1. Look for a documented acquisition or visibility interface on the installed build,
   using the confirmed HUD, tacmap and minimap owners as comparison points.
2. Determine whether native data controls duration or only marking eligibility.
3. Prefer the smallest native-data experiment. If it is insufficient, establish
   each acquisition/identity/lifecycle/presentation boundary in the adapter contract.
4. Prove one enemy can expire independently; then stagger two enemies, retag each,
   test sync-shot and recon rewards, actor despawn/reuse, reload and map/minimap.
5. Prepare exact change/backup/rollback evidence and independent review. Request
   approval before installing a concrete test package; obtain actual gameplay
   observations before claiming success.

The core's construction does not select runtime modification over the data route.
Pause semantics and final timer duration remain open integration choices. Larger
patrols remain a separate module; no field/count offset has been established.

## Current fade work

The standalone timer can now return a linear opacity multiplier during a
configurable final interval. Retagging restarts the actor's timer, and
binary expiry callers retain their original behavior. The Python probes
passed all 11 tests. The new C++ fade scenario awaits a C++17 compiler.
A live implementation still needs a verified drone tag/retag event and a
normal-enemy-marker alpha control that preserves sync-shot and recon rewards.

## Spotting and native highlight comparison

The installed gameplay database contains a 119-byte
`XCurve_PlayerGameplayModifier_SpottingTimeLimits` record. It is identical
in base and patch and appears in `DBPlayer` at payload offset 6494.
The same player record references `SpottingVisibility` at 6268 and
`SpottingKeepRange` at 6378. The time-limits and keep-range curves have
the same type and size and differ at 17 offsets after their identities.
This establishes a spotting-related data lead. The consuming state,
curve inputs and outputs, and the difference between acquisition time
and already-tagged marker lifetime remain unresolved.

The ordinary `Feedback_Mark` record resolves from `HUDConfig` and links
to focus zoom and default interaction feedback. `Feedback_LosingMark`
has no incoming non-registry ID byte match in the scanned gameplay DB
and no resolved outgoing DB links. The sensor-grenade duration label
resolves through the gadget's buff UI tree, while its behavior variants
link to grenade FX and mode-specific settings. Neither path produced a
verified connection to the ordinary drone-tagged enemy icon.

Next compare the spotting curves against same-type curves with known
inputs and test vanilla reacquisition separately from temporary gadget
highlight. A scratch change becomes meaningful once a specific field
can be tied to a tagged actor's lifetime or opacity. This pass used
read-only game inputs and produced no candidate archive.

### Mark lifetime and solo ownership

Same-type curve comparison found a key count at payload offset 13 and
candidate X/Y float pairs at `29 + 42 × index`. The pairs reproduce the
sequence of combo inputs 0 through 10 in the hunted-mark comparison
curve. `SpottingTimeLimits` has pairs (0, 1) and (200, 0.3).
`XCurve_TimeToLoseMark_ByStealth` has pairs (0, 1) and (100, 0.25).
These values identify curve keys. Their units and the runtime call sites
remain unverified.

`Time to Lose Mark Code` references the stealth curve and
`DBFloatStatDescriptor_TimeToLoseMark`. The stat registry is its only
other resolved DB owner. The separately named
`ExposedSetting_TimeToLoseMark` is referenced by the match settings page
and PvP variants. These records are byte-identical in base and patch.
The exposed match control is outside the solo mod scope. The registered
stat has no verified link to ordinary Story drone tags.

The solo XP action `DBXPAction_PVE_DroneAndBinocularMarking` resolves to a
shared drone/binocular filter. The Recon Mastery bonus has its own
drone-specific filter. These identify reward consumers to preserve and
provide no presentation or retag callback. Keep those records intact.
No scratch or live patch was generated because the tested data still
does not isolate a solo marker lifetime or opacity field.

### Drone-tag event to HUD search

In the 31-byte event-stat condition family, the float at payload offset
22 agrees with the named 5-, 10-, 20-, 30-, and 60-second variants. The
30-second drone variant references `DBEventFilter_Tag_Drone`, but has no
incoming non-registry DB match. The 5- and 20-second comparators have
weapon bonus and equipment passive consumers. This identifies the
30-second value as part of a stat-condition layout. Its scope does not
establish a normal-marker presentation lifetime.

Decoded all 4,975 indexed Phoenix containers in the two UI forges and
looked for the exact gameplay record IDs for mark loss, the drone
filters, HUDConfig and the mark feedback records. There were no
matches. The selected enemy UI widget GUIDs did not occur in
`Feedback_Mark`, `Feedback_LosingMark`, or `HUDConfig` in either
GUID byte order. A read-only check of both installed executables also
found none of these record IDs or exact record names as ASCII or
UTF-16LE. This rules out a direct lookup using those literal forms in
the surveyed files. The remaining boundary is how the engine feeds
actor identification state into the supported HUD marker graph.

No game files were written.

### Phoenix widget body links

The `widget_graph.py --body-links` probe now reports the byte offsets of
known dependency GUIDs inside parsed widget bodies, using little-endian
GUID serialization. On the installed build, all 22 HUD marker trailer
dependencies had at least one body occurrence. The HUD root has two
`ValueTweener` links (4256 and 4599), a `FeedbackPreMark` link (5003),
and a separate `SyncShotMarker` link (6710). Both map roots reference the
common enemy feedback object and `DetectionState` and have no direct
`ValueTweener` dependency. The tweener itself references the shared
timer and animator twice each.

These offsets locate serialized references. They do not identify
which event invokes the tweener or which property it writes. The next
data step is to decode the local binding records that connect those
references to event inputs and output properties. The tool reads only
game inputs and passed all 12 Python marker tests.

### Component framing comparison

Compared component GUID occurrences within decoded base UI widget bodies.
The tweener GUID appeared 582 times. Of those, 581 shared the six-byte
prefix seen in both enemy HUD tweener references. The remaining occurrence
was inside the component itself. Crosshair, radio, player, and map
widgets also use the same prefix. The two enemy HUD references share a
suffix prefix as well, but contain different subsequent local identifiers.
The shared framing identifies an ordinary component reference and gives
no evidence of a drone-specific event or an opacity property.

The comparison found 179 timer and 797 animator GUID occurrences, each
across 17 six-byte prefix variants. Timer and animator links within the
enemy tweener share the same five bytes immediately before the GUID.
Independent evidence of the local binding targets and event dispatch is
still needed. No resource edit, scratch forge, or live deployment was
performed.

### Enemy HUD local instance references

The two tweener resource references have distinct 16-byte local
identifiers 27 bytes later, at body offsets 4283 and 4626. Those
identifiers recur at offsets 9118 and 9160 in a 42-byte-stride table.
Adjacent records likewise point back to the local instances for
`FeedbackPreMark`, `MarkerDetectionNpc`, `FeedbackIconDistance`, and
other widget children. This is evidence of a local instance table,
independent of the outer dependency catalog. No sync-shot instance
was identified among the twelve entries examined.

The corresponding tweener instance records contain floats 0.0 and
10.0 at the same relative offset (+56 from the resource GUID).
No field name, unit, trigger, or presentation target was established
for the scalar. Resolve the local property identifiers and event
connections before treating it as a fade or lifetime value. The
inspection was read-only.


A follow-up scan matched the enemy tweener's field framing in 62
instances across base UI widgets. Values included -13, -10, -4, 0,
3, 10, 48, 81 and 754. The framing occurs in menu layout, cursor,
sync-shot and unrelated feedback widgets. This range and distribution
give no basis for interpreting the enemy instance's 10 as seconds.
Do not use that scalar as the marker lifetime.

### Live Story-mode log observation

A read-only watcher captured new GRB Tweaks log entries during a Vulkan
launch and a player-run Story-mode drone tag and retag. It recorded
startup, rendering and camera activity. No entry attributable to a
tag, retag, ordinary marker visibility, or marker opacity appeared in
the captured interval. This establishes the limits of this log as a
trace source. It provides no evidence about whether the game dispatched
a retag event internally. The player confirmed that the ordinary icon remained visible on aiming
at the same enemy again after the approximately 15-second interval. This
establishes visual persistence over that interval. Whether the game
registered another acquisition, replayed a cue, or granted recon credit
remains unknown. Private logs and addresses stay local.

The player repeated the test on fresh enemies and again reported that
their icons stayed visible. The watcher saw no new log entries during
that run. Repeating this test with the same logger cannot identify the
native event. The next experiment needs a marker-specific observation
point: identify a reversible normal-icon presentation control, then run
a one-variable solo test against the captured baseline.

## Global HUD toggle lead

The settings archive has enabled and disabled enemy-marker preview
images. A scan of exact preview IDs across the Phoenix containers
found no references. The only indexed owners of the ordinary enemy
HUD marker widget are the in-game enemy marker container and
`SettingsColorblindTemplateNMY`. The latter embeds four instances for
the preview and gives a comparator independent of live actors.

The in-game container links the common enemy feedback object,
`EnumLoader`, `FeedbackDisplayType`, `GlobalSettingRPG`, and the
ordinary marker widget. The droid and event-NPC containers also
reference the same enum loader and display type. The RPG setting
object is referenced by 46 widgets including gear, tooltips, and
other feedback, so its presence does not identify the enemy HUD
toggle. The current graphics INI contains no visible HUD marker key.
No live settings were modified.

The next solo comparison is to tag two targets and disable only
Enemy Markers. Check normal HUD icons, tacmap markers and any
sync-shot indicator. Restore the original setting without retagging.
Whether both original icons return will help distinguish a display
control from a change to identification state. The runtime actor
binding and a per-marker override are still unverified.

### Preview comparison narrows the tweener field

The colorblind preview embeds three similarly laid-out enemy marker
instances. Their vector-shaped field uses the same nine-byte property
descriptor found immediately before the live enemy tweener values.
The first float is 40, -40, and -120 across the preview copies, with
uniform 80-unit spacing. The ordinary live tweener instances both
have zero in that first float. The previously noted 0 and 10 values
are the second float of the same field. This is evidence for a layout
vector rather than an independent lifetime scalar. No change to it
is planned.

The forward and backward transition fade widgets use the exact same
`ValueTweener` resource as the enemy HUD. Neither has that position
descriptor in the portion between its tweener and image references.
The fade widgets provide a more specific control for comparing how
hosts bind this generic tweener. Their local output property and the
enemy actor event remain unresolved. All inputs were read-only.

### Archetype icon scope

The Phoenix enum trailer uses the `00 10` header in all 284 enum
resources surveyed in the base UI archive. The dependency probe now
validates this layout. The enum named `NpcArchetype` embeds literals
that resolve to rifleman, breacher, officer, drone carrier, other role
icon assets and an invisible fallback. Its only confirmed incoming
owner is `NpcMarker`, previously traced to the raid boss marker.

There is also a separate graphic widget named `NpcArchetype`, used
by the normal live enemy HUD. It has an inline circle texture reference,
but the widget is shared by the rebel marker and the raid marker.
Replacing its texture globally would affect more than the targeted
enemy icon. The live enemy parent and the relevant enum icon table
do not directly reference one another in the surveyed assets.
The shader/opacity target and drone retag binding remain open.
All 13 Python marker tests passed. No game files changed.

## Reversible normal HUD visual test

The exact CRC32 of `Color` resolves to a repeated property in the
palette, transition fades, and ordinary enemy HUD widget. In the
ordinary HUD widget's local archetype child instance, the inline
white color is followed by a float of 1.0. This is consistent with
an alpha multiplier, though runtime behavior still needs verification.
The neighboring palette-driven color follows different framing.

The scratch patch changes only that local float from 1.0 to 0.5.
It does not edit the shared archetype component, the sync-shot child,
any gameplay record, or the patrol forge. The UI archive's ordinary
enemy widget has no override in the numbered UI patch. One payload
byte changed. Resource metadata and lengths were preserved; the
original compression reproduced byte-for-byte and the candidate
reopened. Across 15,434 forge entries, only the selected index row
and appended candidate block differ from the verified live backup.

- Original UI forge SHA-256 `16d5d8557e539a70b646ebbe1f319a657cd1ed88c9646d3003aa0f06f440d25b`
- Candidate UI forge SHA-256 `364f66d8a5ddf2df1ea77e66ee8bef91c8122e7324c43c2b96bd1053437a3d8d`

The test hypothesis is that a normal enemy icon element becomes dimmer
in solo Story while sync-shot and map markers stay visually unchanged.
The candidate also affects the settings preview calling this widget.
Check the normal icon in comparable lighting before and after, then
restore the verified backup. A successful static opacity test would
establish a presentation point but would not implement per-actor
timing or prove a drone retag event.

The player approved the test. After the game and Vortex exited, the UI
candidate was installed and verified by hash. The expanded patrol forge
matched its expected hash both before and after. The exact original UI
archive remains available for rollback. Solo visual verification is pending.

### Drone versus binocular filter discriminator

The Story reward filter for drone or binocular tagging and the
drone-only stat filter are byte-identical after the ClassID except for a
length-prefixed source list. At payload offset 188, the drone-only
record has one 32-bit entry (4) and the combined record has two
(4 and 3). Drone-specific Recon Mastery filters repeat the single-entry
list despite their extra criteria. This supports interpreting 4 as
drone and 3 as binoculars within this filter layout.

The object framing identifier at offset 21 is shared by all
1,314 gameplay event filters. Its literal appears in both executables
and is not a usable signature for the tag dispatcher. The source
lists discriminate accepted events in data. They do not establish
where the events are emitted, whether retags emit them, or what
identity the payload carries. No reward records were edited. The
installed static HUD test is still awaiting a gameplay observation.


The installed candidate UI and expanded patrol forge both rehashed
as expected in a follow-up. Breakpoint was closed and no post-install
Steam screenshot was available. The ordinary marker outcome is still
pending.

An aligned comparison of all 1,314 event filters isolated a serialized
tag-adjacent token present in all 16 named `DBEventFilter_Tag_*`
records. A relocation-tolerant scan also found it in 14 other records,
including aiming and fallen-enemy intel filters. The token is therefore
insufficient to identify tag dispatch. No trace signature was selected
from this match.

### First live opacity observation

With the candidate UI archive active, the player reported that the
rifleman's marker looked the same. The post-install screenshot shows a
visible marker in the drone view, along with its range and rifleman
inspection card. The capture does not show the ordinary on-foot view or
a matched before/after comparison, so it gives no positive evidence that
the edited local value changes the intended icon. The candidate and
expanded patrol archives both matched their expected hashes afterward.
A post-drone screenshot of the same actor is the remaining visual check
before deciding whether to discard this candidate and restore the UI.

The player then reported no change after the on-foot check. The tested
field produced no visible effect in either observed view and is no longer
a candidate for the normal icon fade. No matched on-foot image pair was
available. The rollback copy rehashed correctly and the game and Vortex
were still running at the rollback preflight, so restoration is pending.

After Breakpoint and Vortex exited, the original UI archive was restored.
The restored UI and active expanded patrol archive both matched their
expected hashes. Further icon work is deferred while patrol expansion
is the focus.
