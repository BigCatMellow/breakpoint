# Timed marker behavior core

Original, portable C++17 logic for the existing temporary-marker project. It is
**not a Breakpoint plugin or a working game mod**. No native actors, engine API,
DLL entry point, renderer, memory reads/writes, loader or copied runtime code is
used. A data-only solution remains preferable if local evidence supports one.
This core supplies reusable behavior if an appropriate adapter becomes necessary.

## Implemented behavior

- Accepted drone acquisition starts an independent timer for one actor.
- Active or expired retagging resets that actor's timer without creating duplicates.
- At `elapsed >= lifetime`, suppress only the normal enemy marker channel.
- An optional fade duration linearly reduces normal-marker opacity before expiry.
  A zero duration preserves instant expiry for existing callers.
- Sync-shot and other channels always defer to vanilla.
- Unknown actors and other detection sources are left unchanged.
- Death/despawn removes only the exact actor generation.
- Advancing the world/session clears old state and rejects old-session events.
- Disable clears state and restores vanilla presentation. Re-enable starts with
  no timers; a fresh valid tag is required to manage an actor again.
- Bookkeeping is bounded; capacity exhaustion leaves new actors vanilla and returns
  an explicit result. Existing entries, including expired ones, are not evicted.

60 seconds and 4,096 tracked entries are provisional constructor defaults. The
latter bounds our bookkeeping, not enemy counts or engine actor budgets. There is
no in-game configuration menu. Lifetime/capacity must be positive. Construct a new
core to change these values and deliberately reset state; hot-reloading them is
not implemented.

Expired entries are retained until actual cleanup. Forgetting them on expiry
would let the game's persistent identification marker reappear on the next query.
The adapter must deliver death/despawn cleanup promptly. A missed cleanup may
consume capacity until the next session reset, but must not evict another actor's
expired suppression.

## Adapter contract — these are required inputs, not discovered game interfaces

| Boundary | Adapter obligation |
| --- | --- |
| Actor identity | Issue a nonzero session/actor/generation triple. Prove actor lifetime and handle reuse; never pass a raw address as sufficient identity. Reject callbacks for retired generations before both acquisition and presentation calls. |
| Session | Call `begin_session` with a strictly increasing nonzero identifier after every load/world reset. Drain/ignore old events; never reuse a session ID. |
| Acquisition | Call `identify` once for an actual drone acquisition/reacquisition. A persistent identified bit or repeated render query is insufficient. Other sources cannot create or renew timers. |
| Time | Supply nondecreasing `uint64_t` milliseconds on accepted operations within each session. Compute elapsed time in the adapter; the core does not choose wall time vs active gameplay time. Pause behavior remains a future integration decision. Never use the system date/time clock. |
| Presentation | For a live actor's normal marker, multiply existing alpha by `core.opacity_multiplier(...)` where the native surface exposes alpha. For binary visibility use `vanilla_visible && !core.suppress(...)`. Preserve the game's decision to show the marker. Check channel provenance before gating. |
| Cleanup | On death/despawn call `remove` for the exact triple. Do not send only an address/index which could now belong to a different actor. Vanilla remains responsible for removing corpse markers. |
| Threading | Serialize acquisition, cleanup, query, toggle and reset calls on one owner thread. The core is not thread safe. A future event queue must preserve actor/session provenance and delivery order. |
| Errors | Catch invalid-clock/session exceptions at the adapter boundary, report the problem and disable/restore the adapter's visibility override. Capacity exhaustion must be logged; do not silently claim all actors are managed. |
| Shutdown | Restore native presentation before removing any future adapter/hooks. Clearing a map alone cannot prove hook unloading is safe. |

Generation keys isolate entries; they do not establish liveness. After `remove`,
a delayed acquisition for that same retired key could recreate bookkeeping if the
adapter forwards it. The adapter must consult its live-generation registry and
discard the callback. Session rejection alone cannot solve within-session retirement.

The core does not clear identification flags, grant recon rewards, change sync-shot,
create markers, enumerate enemies, or touch map/minimap markers. Those statements
are about this standalone logic; they are **not evidence that an eventual game
integration preserves those systems**. Rewards, map/HUD consistency and stable
identity still require explicit in-game verification.

Ignored old-session/invalid-identity/disabled/other-source events and unmanaged
channels do not advance the core clock. A stale callback cannot freeze a new
session by reporting a far-future timestamp. Accepted operations and normal-channel
queries reject clock regressions before changing timer state.

## Offline verification

The gradual-fade scenario checks the fade boundary, midpoint, expiry, staggered
actors, retagging, and sync-shot isolation. The revised C++ suite still needs
a run on a host with a C++17 compiler.

From repository root, using Python 3 and an already available `g++` with C++17
support. The runner compiles into a temporary directory and removes it afterwards:

```bash
python3 tests/markers/run.py
```

Optional address/undefined-behavior checks with a supporting GCC installation:

```bash
python3 tests/markers/run.py --sanitize
```

The test executable is original test code and runs without the game, third-party
source or DLLs. It covers independent deadlines, exact boundaries, active and expired
retagging, unrelated channels/sources, actor reuse, delayed callbacks, cleanup,
session resets, toggles, capacity, invalid clocks and large timestamps. Elapsed
comparison avoids adding a deadline that could overflow.

No build tool or dependency was installed. Tests were compiled and run on Linux;
no Windows compiler, loader, real archive or game verification occurred.

Verification on this host: normal tests and AddressSanitizer/UndefinedBehaviorSanitizer
passed all 54 checks. LeakSanitizer's final process scan fails under this host's tracing
restrictions; the successful sanitizer run used `ASAN_OPTIONS=detect_leaks=0`. This is
not a passing leak-sanitizer result. On an ordinary host, keep the default scan.

Independent review passed the standalone logic and independently reproduced both
54-check runs. It identified the retired-generation contract gap above; the adapter
requirements and source comments now state that boundary explicitly. No adapter
or actor-liveness implementation is being claimed.
