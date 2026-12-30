A weather service smooths a row of readings: the value reported at a position is the average of that reading together with the `r` readings on each side, rounded **down** to a whole number.

Return an array with one entry per position: that average, or `-1` when the range of `r` either side would run off the end of the row.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `0 <= r <= 10^5`
- `0 <= nums[i] <= 10^5`
- `the totals can exceed a 32-bit integer, so use 64-bit arithmetic`
