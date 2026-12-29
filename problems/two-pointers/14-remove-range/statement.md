A lab discards every reading that falls inside a faulty band of its instrument, and keeps the rest in the order they were taken.

Return the kept readings: every entry of `nums` that is **less than `lo` or greater than `hi`**, in the original order. Do the compacting inside `nums` with a writer index rather than building a second list.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= lo <= hi <= 10^9`
