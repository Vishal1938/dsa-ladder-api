A sensor dashboard shows the median of the last `k` readings, because a median ignores the occasional wild spike.

Return an array holding the median of every window of `k` consecutive values of `nums`, left to right. When `k` is even the median is the average of the two middle values.

**Constraints**
- `1 <= k <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `an answer within 10^-5 of the true value is accepted`
