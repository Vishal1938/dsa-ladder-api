A ticket office posts a sorted list of price bands, and the same band may be listed more than once. For a given budget the clerk needs the last band on the list that is strictly cheaper than it.

For each entry of `queries`, return the index of the **last** value in `sorted` that is strictly less than it, or `-1` if there is none. `sorted` is in non-decreasing order.

**Constraints**
- `1 <= sorted.length <= 2 * 10^5`
- `1 <= queries.length <= 10^5`
- `-10^9 <= sorted[i], queries[j] <= 10^9`
- `sorted is in non-decreasing order`
