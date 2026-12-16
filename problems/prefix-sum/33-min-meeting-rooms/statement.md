A company books meetings as `[start, end]`, where a meeting occupies its room from `start` until just before `end`: a room freed at time 7 can host a meeting that starts at 7.

Return the fewest rooms needed so that no two meetings share one.

**Constraints**
- `1 <= meetings.length <= 2 * 10^5`
- `0 <= start < end <= 10^9`
