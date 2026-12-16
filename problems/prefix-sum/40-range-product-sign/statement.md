A ledger holds a factor for each day. Each question `queries[j] = [l, r]` asks only for the **sign** of the product of the factors from day `l` to day `r`, both included.

Return an array `answer` where `answer[j]` is `1` if that product is positive, `-1` if it is negative and `0` if it is zero.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `1 <= queries.length <= 2 * 10^5`
- `0 <= l <= r < nums.length`
