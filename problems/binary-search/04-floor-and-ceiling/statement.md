A hardware shop stocks drill bits in distinct ascending sizes. For a requested size the counter needs the largest bit that is no bigger than it, and the smallest bit that is no smaller.

Each query is a single number `q`. For each one return `[i, j]` where `i` is the index of the largest value at most `q` and `j` the index of the smallest value at least `q`. Use `-1` for either when no such value exists. Values in `sorted` are distinct and ascending.

**Constraints**
- `1 <= sorted.length <= 2 * 10^5`
- `1 <= queries.length <= 10^5`
- `each queries[j] holds exactly one number`
- `-10^9 <= sorted[i], queries[j][0] <= 10^9`
- `sorted is in strictly increasing order`
