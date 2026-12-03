#pragma once

#include <cstddef>
#include <cstdint>
#include <map>
#include <stdexcept>
#include <tuple>

namespace breakpoint::markers {

// Adapter-issued identities, never raw game pointers or guessed native handles.
struct ActorKey {
    std::uint64_t session;
    std::uint64_t actor;
    std::uint64_t generation;

    bool operator<(const ActorKey& other) const {
        return std::tie(session, actor, generation) <
               std::tie(other.session, other.actor, other.generation);
    }
};

enum class AcquisitionSource { drone, other };
enum class MarkerChannel { normal_enemy, sync_shot, other };
enum class TagResult { accepted, ignored, capacity_reached };

// Standalone behavior core. No engine access, rendering, hooks or gameplay writes.
// All calls must be serialized by a future adapter on one owning thread.
class TimedMarkers {
public:
    // 60 seconds is provisional. Capacity bounds our bookkeeping, not game actors.
    explicit TimedMarkers(std::uint64_t lifetime_ms = 60000,
                          std::size_t capacity = 4096)
        : lifetime_ms_(lifetime_ms), capacity_(capacity) {
        if (lifetime_ms == 0 || capacity == 0) {
            throw std::invalid_argument("Lifetime and capacity must be positive");
        }
    }

    // Advance the adapter-issued session after every world/save reload.
    // A rejected reset preserves the previous session and all its state.
    void begin_session(std::uint64_t next_session) {
        if (next_session == 0 || next_session <= session_) {
            throw std::invalid_argument("Session must increase without reuse");
        }
        session_ = next_session;
        tagged_at_.clear();
        last_time_ms_ = 0;
    }

    // Disabling restores vanilla visibility; re-enabling requires fresh tags.
    void set_enabled(bool enabled) {
        if (enabled != enabled_) {
            tagged_at_.clear();
            enabled_ = enabled;
        }
    }

    // Caller must discard acquisition callbacks for dead/retired generations.
    TagResult identify(ActorKey key, AcquisitionSource source,
                       std::uint64_t now_ms) {
        if (!enabled_ || !valid_session_key(key) || source != AcquisitionSource::drone) {
            return TagResult::ignored;
        }
        check_time(now_ms);
        const auto found = tagged_at_.find(key);
        if (found != tagged_at_.end()) {
            found->second = now_ms;
            return TagResult::accepted;
        }
        if (tagged_at_.size() >= capacity_) {
            return TagResult::capacity_reached;
        }
        tagged_at_.emplace(key, now_ms);
        return TagResult::accepted;
    }

    // False means defer to vanilla; it never creates/shows an otherwise hidden mark.
    // Expired entries stay until death/despawn/reset so old markers stay suppressed.
    bool suppress(ActorKey key, MarkerChannel channel, std::uint64_t now_ms) {
        if (!enabled_ || !valid_session_key(key) || channel != MarkerChannel::normal_enemy) {
            return false;
        }
        check_time(now_ms);
        const auto found = tagged_at_.find(key);
        return found != tagged_at_.end() && now_ms - found->second >= lifetime_ms_;
    }

    // Death/despawn removes the exact generation only. Stale events cannot erase
    // a new actor which reused a native slot or address.
    void remove(ActorKey key) { tagged_at_.erase(key); }

    std::size_t tracked_count() const { return tagged_at_.size(); }
    std::uint64_t session() const { return session_; }

private:
    // Shape/session validation only; the adapter must validate actor liveness.
    bool valid_session_key(ActorKey key) const {
        return session_ != 0 && key.session == session_ && key.actor != 0 &&
               key.generation != 0;
    }

    void check_time(std::uint64_t now_ms) {
        if (now_ms < last_time_ms_) {
            throw std::invalid_argument("Monotonic clock moved backwards");
        }
        last_time_ms_ = now_ms;
    }

    std::uint64_t lifetime_ms_;
    std::size_t capacity_;
    std::uint64_t session_ = 0;
    std::uint64_t last_time_ms_ = 0;
    bool enabled_ = true;
    std::map<ActorKey, std::uint64_t> tagged_at_;
};

} // namespace breakpoint::markers
