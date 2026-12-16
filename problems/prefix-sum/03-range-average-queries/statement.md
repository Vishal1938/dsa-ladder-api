A weather station stores one temperature reading per hour in `nums`. Each question `queries[j] = [l, r]` asks for the **average** reading over hours `l` to `r`, both ends included.

Return an array `answer` where `answer[j]` is that average.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= queries.length <= 2 * 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `0 <= l <= r < nums.length`
- `an answer within 10^-5 of the correct average is accepted`
