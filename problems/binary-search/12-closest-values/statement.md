A tyre depot stocks wheels in ascending sizes. For each size a customer asks for, the depot offers the stocked size closest to it.

For each entry of `queries`, return the value in `sorted` nearest to it. When two stocked sizes are equally near, return the **smaller** one. `sorted` is in non-decreasing order.

**Constraints**
- `1 <= sorted.length <= 2 * 10^5`
- `1 <= queries.length <= 10^5`
- `-10^9 <= sorted[i], queries[j] <= 10^9`
- `sorted is in non-decreasing order`
