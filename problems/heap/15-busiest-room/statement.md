A building has `n` meeting rooms numbered from 0. Bookings are taken in order of start time; each one goes into the lowest-numbered room that is free at that moment. If every room is busy, the booking waits for the first room to free up and then runs for its full original length, delayed.

`meetings[i]` is `[start, end]` and all the start times are different. Return the room that holds the most bookings; to make the answer unique, return the smallest such room number.

**Constraints**
- `1 <= n <= 10^5`
- `1 <= meetings.length <= 10^5`
- `1 <= start < end <= 2 * 10^9`
- `the start times are all different`
- `end times can run past what an int holds once bookings are delayed`
