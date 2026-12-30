A production line logs the machine that made each item. An inspector wants the tightest run of consecutive items that still contains at least `k` items from machine `x`.

Return the length of the shortest such run, or `-1` if no run contains that many.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= k <= nums.length`
- `-10^9 <= nums[i], x <= 10^9`
