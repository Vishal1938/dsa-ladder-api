A radio station logs the id of each track it plays. For every stretch of `k` tracks in a row, the schedulers want to know how much variety it had.

Return an array `answer` where `answer[i]` is the number of **different** ids among `nums[i], nums[i + 1], …, nums[i + k - 1]`. The answer therefore has `nums.length - k + 1` entries.

**Constraints**
- `1 <= k <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
