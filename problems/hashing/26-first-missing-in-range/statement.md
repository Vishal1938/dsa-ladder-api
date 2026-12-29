A depot of `n` lockers, numbered `1` to `n`, keeps a log of which locker each delivery went into. Every entry in the log is a real locker number, but a locker may appear many times, and some may never appear.

Return the smallest locker number from `1` to `n + 1` that is **not** in the log. Use only a constant amount of extra memory beyond the array you were given.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= nums[i] <= nums.length`
- `only a constant amount of extra memory may be used`
