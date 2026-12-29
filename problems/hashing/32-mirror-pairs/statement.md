A gauge reports one reading per second: `nums[i]` is the reading at second `i`. A pair of seconds `i < j` is **mirrored** if the reading fell by exactly one per second in between, that is `nums[i] - nums[j] == j - i`.

Return the number of mirrored pairs.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
