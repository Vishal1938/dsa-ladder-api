A quality report takes every run of consecutive readings, notes the worst reading in each run, and adds all those worst readings up.

Return that total over all non-empty runs of consecutive values of `nums`. To avoid counting a run twice when readings tie, treat a value as owning the stretch reaching back past strictly larger values and forward past larger-or-equal ones.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= nums[i] <= 10^4`
- `the answer fits in a signed 64-bit integer`
