A factory logs hourly output and counts a shift of `k` hours as productive when its **average** output is at least `threshold`.

Return how many of the windows of `k` consecutive values in `nums` are productive.

**Constraints**
- `1 <= k <= nums.length <= 2 * 10^5`
- `0 <= nums[i] <= 10^4`
- `0 <= threshold <= 10^4`
