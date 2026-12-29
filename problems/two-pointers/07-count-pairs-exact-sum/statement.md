A shop runs a “any two items for exactly `target`” offer. The price list is in increasing order and the same price may appear several times, once per item.

Count the index pairs `i < j` with `sorted[i] + sorted[j] == target`. `sorted` is already in non-decreasing order.

**Constraints**
- `1 <= sorted.length <= 2 * 10^5`
- `-10^9 <= sorted[i] <= 10^9`
- `-2 * 10^9 <= target <= 2 * 10^9`
- `sorted is in non-decreasing order`
