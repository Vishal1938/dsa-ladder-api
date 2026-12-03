A filing clerk has a sorted drawer of reference numbers and a pile of new cards to file. For each card they need the position it should be inserted at, counting from the front.

For every value in `targets`, return the number of entries of `sorted` that are **strictly smaller** than it. That is the index it would occupy. Values in `sorted` may repeat, and a value already present belongs at the position of its first copy.

**Constraints**
- `1 <= sorted.length <= 10^5`
- `1 <= targets.length <= 10^5`
- `-10^9 <= sorted[i], targets[j] <= 10^9`
- `sorted is in non-decreasing order`
