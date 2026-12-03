# Marker investigation 04 — runtime precedents and remaining interfaces

2026-12-03. Offline research only; no source integration, package modification,
process access, installation or in-game test.

## What changed

Two author-described runtime mods provide more specific leads than the existence of
a DLL loader alone. They still do not expose a documented marker API.

| Lead | Primary-source behavior | Useful evidence / limit |
| --- | --- | --- |
| [Redactive, Nexus 2258](https://www.nexusmods.com/ghostreconbreakpoint/mods/2258) | Author describes per-enemy HUD boxes for living, visible enemies, removing boxes on death and skipping occluded/distant enemies; DLL via Plugin Loader, DX11 | AUTHOR REPORTED precedent for enemy selection and custom presentation. It does not establish drone-identification events, original marker suppression, expiry, retagging or a reusable public interface. |
| [Fear the Audio, Nexus 2293](https://www.nexusmods.com/ghostreconbreakpoint/mods/2293?tab=description) | Author describes movement-driven suspicion/escalation and a log message identifying an installed suspicion-meter alert hook | AUTHOR REPORTED evidence of a targeted gameplay hook, not a player's directional-hearing API. Enemy hearing the player is the reverse direction of our possible sound-contact indicator. No data/source reuse authorized. |
| [Plugin Loader, Nexus 2213](https://www.nexusmods.com/ghostreconbreakpoint/mods/2213?tab=description) | Loads DLL mods; F9 status/controls; menu targets DX11 and reports no Vulkan support | Loading a DLL does not provide actor identities, drone events, marker renderer access, spawn functions or safe unload of arbitrary hooks. |
| [Priler GRB Tweaks, Nexus 2032](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032?tab=description) | Advertises gameplay changes and a forge redirection loader | Author-reported data-loading option is separate from gameplay extension APIs. Keep every unrelated enemy-stat tweak at baseline in a future controlled test. |

These are **author-reported behaviors retrieved from primary page search results**.
Direct page opens failed; no binaries or source for these mods were examined.
Targeted searches did not locate a documented public SDK/source interface suitable
for our feature. No dependency selected; no claims about compatibility or licenses
beyond each author's published permissions.

## Questions a viable marker implementation must answer

| Required interface | Smallest convincing evidence | Failure to avoid |
| --- | --- | --- |
| Drone identification event and stable actor identity | Two actors tagged at different times produce distinct identities and timestamps; refresh yields same actor | Starting timers from proximity or all visible enemies; pointer reuse transferring a tag to a different actor |
| Read identification state separately from visibility | One identified actor can hide its normal marker without losing intended gameplay state | Clearing identification triggers rewards/challenges again or breaks sync-shot |
| Per-actor marker visibility gate | Expire one marker while another remains and sync-shot still works | A global HUD toggle hides everything and later reveals expired marks |
| Refresh/reacquisition | Retag one expired enemy without granting repeated rewards | Auto-refresh from persistent engine identification makes expiry impossible |
| Lifecycle and save/world transitions | Death, despawn, reload and mode changes clear stale presentation state | Dereferencing destroyed actors or showing markers on recycled identities |
| Map/minimap and scan-source distinction | Controlled tests show which views and scanner sources share state | HUD timer expires but map still gives precise position; ordinary recon triggers tags unintentionally |

Prefer the existing native presentation path if data exposes the right control.
The small `DBAIMarkConfig` family remains an **eligibility-versus-duration**
experiment; 25-byte records alone prove neither. Redactive makes custom presentation
more plausible but does not make it the first route: recreating markers adds
projection, occlusion and synchronization work and still needs a verified way to
suppress the originals selectively.

A presentation-only expiry may keep identification bookkeeping intact, but a
persistent identified flag alone cannot reliably tell us when the player **retags**
an already identified actor. A distinct reacquisition/scan event is required. This
is a design risk to test, not an implementation detail to assume away.

## Sound-contact idea — separate future module

The repo's first two modules remain timed markers and expanded patrols. This note
preserves research relevance without approving implementation of a third module.

If a future player-facing heard-contact indicator is explored, require evidence of
an enemy sound event and its player-relative audibility. A list of hidden actor
positions is insufficient. Show a coarse bearing or uncertain region, not an exact
tracking marker; stop updating when the sound stops, expire quickly, and do not
promote a heard contact into an identified target. Audio mix/bus gains, occlusion,
background chatter, repeated footsteps and hearing accessibility all need explicit
tests. Do not infer audibility from distance alone.

Fear the Audio modifies how enemies react to the **player's** movement. It neither
implements nor proves this reverse player-perception channel. Its permissions
require author consent for modification/reuse, including AI-assisted derivatives;
no source, assets or implementation were copied or adapted.

## Next permitted step

Collect the installed build and actual marker-config records first. Record the
DX11/Vulkan executable, installed loaders, their versions and active redirect roots.
Inspect logs/config privately without changing them. If data-only experiments expose
only eligibility, identify a permitted documented interface or independently research
the required lifecycle/event/presentation boundaries on local copies. A DLL loading
success is not a successful marker prototype. Runtime installation and experiments
still require approval for a concrete reviewed package.
