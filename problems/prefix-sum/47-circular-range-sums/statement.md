Sensors are mounted in a ring, their readings stored in `nums`. Each question `queries[j] = [l, r]` asks for the total of the readings met by walking round the ring from `l` to `r`, both included — so if `l` is greater than `r` the walk passes the last sensor and carries on at the first.

Return an array `answer` where `answer[j]` is that total.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= queries.length <= 2 * 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `0 <= l < nums.length`
- `0 <= r < nums.length`
