A lab compares pairs of readings: two readings are **paired off** when they differ by exactly `d`, in either direction.

Find two positions `i < j` with `|nums[i] - nums[j]| == d` and return `[i, j]`. If several pairs work, pick the one with the **smallest `j`**; if there is still a tie, pick the **smallest `i`**. Return `[-1, -1]` if no two readings differ by `d`.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `0 <= d <= 10^9`
