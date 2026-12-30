A board game has squares in a line, each worth some number of points, which may be negative. A counter starts on the first square, must finish on the last, and each move may carry it forward between `1` and `k` squares.

Return the largest total the counter can collect, counting the first and last squares.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `1 <= k <= nums.length`
- `-10^9 <= nums[i] <= 10^9`
