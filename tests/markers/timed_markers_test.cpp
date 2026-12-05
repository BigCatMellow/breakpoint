#include "timed_markers.hpp"

#include <cstdlib>
#include <iostream>
#include <limits>

using namespace breakpoint::markers;

namespace {
int checks = 0;
void expect(bool condition, const char* label) {
    ++checks;
    if (!condition) {
        std::cerr << "FAIL: " << label << '\n';
        std::exit(1);
    }
}

template<class F> void rejects(F action, const char* label) {
    bool caught = false;
    try { action(); } catch (const std::invalid_argument&) { caught = true; }
    expect(caught, label);
}

constexpr ActorKey a{1, 11, 1}, b{1, 12, 1};
constexpr auto drone = AcquisitionSource::drone;
constexpr auto normal = MarkerChannel::normal_enemy;

void independent_expiry() {
    TimedMarkers core(60000);
    core.begin_session(1);
    expect(core.identify(a, drone, 0) == TagResult::accepted, "tag A");
    expect(core.identify(b, drone, 20000) == TagResult::accepted, "tag B later");
    expect(!core.suppress(a, normal, 59999), "A just before expiry");
    expect(core.suppress(a, normal, 60000), "A exact expiry boundary");
    expect(!core.suppress(b, normal, 60000), "B remains managed and unexpired");
    expect(core.suppress(b, normal, 80000), "B own expiry boundary");
    expect(core.suppress(a, normal, 90000), "expired A stays suppressed");
    expect(core.tracked_count() == 2, "expired state retained for suppression");
}

void refresh_and_reacquire() {
    TimedMarkers core(100);
    core.begin_session(1);
    core.identify(a, drone, 0);
    core.identify(a, drone, 90);
    expect(!core.suppress(a, normal, 100), "retag extends active timer");
    expect(core.suppress(a, normal, 190), "refreshed timer expires");
    expect(core.identify(a, drone, 200) == TagResult::accepted, "retag expired A");
    expect(!core.suppress(a, normal, 200), "retag removes suppression");
    expect(core.suppress(a, normal, 300), "reacquired A expires again");
    expect(core.tracked_count() == 1, "retag never duplicates actor entry");
}

void unrelated_channels_and_sources() {
    TimedMarkers core(10);
    core.begin_session(1);
    expect(core.identify(b, AcquisitionSource::other, 0) == TagResult::ignored,
           "other detection sources do not create timers");
    core.identify(a, drone, 0);
    expect(core.identify(a, AcquisitionSource::other, 9) == TagResult::ignored,
           "other detection sources do not refresh timers");
    expect(core.suppress(a, normal, 10), "normal marker expires");
    expect(!core.suppress(a, MarkerChannel::sync_shot, 10), "sync-shot pass through");
    expect(!core.suppress(a, MarkerChannel::other, 10), "other channels pass through");
    expect(!core.suppress(b, normal, 10), "untracked actor pass through");
}

void cleanup_generation_and_session() {
    TimedMarkers core(10);
    expect(core.identify(a, drone, 0) == TagResult::ignored, "session required");
    core.begin_session(1);
    core.identify(a, drone, 0);
    const ActorKey replacement{1, a.actor, 2};
    expect(!core.suppress(replacement, normal, 10), "new generation inherits no old timer");
    core.identify(replacement, drone, 10);
    core.remove(a);
    expect(core.tracked_count() == 1, "stale removal preserves replacement");
    expect(core.suppress(replacement, normal, 20), "replacement keeps its own timer");
    core.remove(replacement);
    core.remove(replacement);
    expect(core.tracked_count() == 0, "death/despawn cleanup is idempotent");
    core.identify(a, drone, 20);
    core.begin_session(2);
    expect(core.tracked_count() == 0, "world reset clears prior actors");
    expect(core.identify(a, drone, 0) == TagResult::ignored, "delayed old-session tag ignored");
    const ActorKey fresh{2, a.actor, 1};
    core.identify(fresh, drone, 0);
    expect(core.identify(a, drone, 999999) == TagResult::ignored,
           "stale session cannot advance current clock");
    expect(!core.suppress(a, normal, 999999), "stale query cannot advance clock");
    expect(!core.suppress(fresh, MarkerChannel::sync_shot, 999999),
           "unmanaged channel cannot advance clock");
    expect(!core.suppress(fresh, normal, 1), "current clock survives ignored events");
    core.remove(a);
    expect(core.tracked_count() == 1, "old-session removal preserves current actor");
    rejects([&] { core.begin_session(2); }, "session reuse rejected");
    rejects([&] { core.begin_session(0); }, "zero session rejected");
    expect(core.tracked_count() == 1 && core.session() == 2, "invalid reset preserves state");
}

void toggle_and_capacity() {
    TimedMarkers core(10, 1);
    core.begin_session(1);
    core.identify(a, drone, 0);
    expect(core.identify(b, drone, 1) == TagResult::capacity_reached, "bounded bookkeeping");
    expect(!core.suppress(b, normal, 10), "overflow actor stays vanilla");
    expect(core.suppress(a, normal, 10), "capacity never evicts expired suppression");
    expect(core.identify(a, drone, 11) == TagResult::accepted, "refresh works at capacity");
    core.set_enabled(false);
    expect(core.tracked_count() == 0, "disable clears timers");
    expect(!core.suppress(a, normal, 100), "disable restores vanilla");
    expect(core.identify(b, drone, 100) == TagResult::ignored, "disabled ignores tags");
    core.set_enabled(true);
    expect(!core.suppress(a, normal, 200), "enable cannot resurrect old suppression");
    core.identify(b, drone, 200);
    core.set_enabled(true);
    expect(core.tracked_count() == 1, "repeated enable does not clear current timer");
    core.remove(b);
    expect(core.identify(a, drone, 201) == TagResult::accepted, "cleanup frees capacity");
}

void gradual_fade() {
    TimedMarkers core(100, 2, 20);
    core.begin_session(1);
    core.identify(a, drone, 0);
    core.identify(b, drone, 50);
    expect(core.opacity_multiplier(a, normal, 79) == 1.0, "full opacity before fade");
    expect(core.opacity_multiplier(a, normal, 80) == 1.0, "full opacity at fade start");
    expect(core.opacity_multiplier(a, normal, 90) == 0.5, "half opacity midway through fade");
    expect(!core.suppress(a, normal, 90), "binary callers suppress only on expiry");
    expect(core.opacity_multiplier(a, MarkerChannel::sync_shot, 90) == 1.0, "sync-shot opacity untouched");
    expect(core.opacity_multiplier(b, normal, 90) == 1.0, "staggered marker has independent fade");
    expect(core.opacity_multiplier(a, normal, 100) == 0.0, "zero opacity at expiry");
    expect(core.opacity_multiplier(b, normal, 140) == 0.5, "second actor fades on its own schedule");
    core.identify(b, drone, 140);
    expect(core.opacity_multiplier(b, normal, 140) == 1.0, "retag restores opacity");
    rejects([] { TimedMarkers invalid(10, 1, 11); }, "overlong fade rejected");
}

void invalid_input_and_large_clock() {
    rejects([] { TimedMarkers core(0); }, "zero lifetime rejected");
    rejects([] { TimedMarkers core(10, 0); }, "zero capacity rejected");
    TimedMarkers core(10);
    core.begin_session(1);
    expect(core.identify({1, 0, 1}, drone, 0) == TagResult::ignored, "zero actor rejected");
    expect(core.identify({1, 1, 0}, drone, 0) == TagResult::ignored, "zero generation rejected");
    core.identify(a, drone, 100);
    rejects([&] { core.identify(a, drone, 99); }, "out of order event rejected");
    rejects([&] { core.suppress(a, normal, 99); }, "backward query rejected");
    expect(core.suppress(a, normal, 110), "clock rejection preserves timer");
    core.begin_session(2);
    const ActorKey fresh{2, 1, 1};
    const auto maximum = std::numeric_limits<std::uint64_t>::max();
    core.identify(fresh, drone, maximum - 10);
    expect(!core.suppress(fresh, normal, maximum - 1), "large clock unexpired");
    expect(core.suppress(fresh, normal, maximum), "elapsed comparison avoids deadline overflow");
}
} // namespace

int main() {
    independent_expiry();
    refresh_and_reacquire();
    unrelated_channels_and_sources();
    cleanup_generation_and_session();
    toggle_and_capacity();
    gradual_fade();
    invalid_input_and_large_clock();
    std::cout << "Passed " << checks << " checks across seven marker-core scenarios.\n";
}
