A sorted log of measurements can hold the same reading many times in a row, and an auditor needs the exact span each reading occupies.

For every value in `targets`, return `[first, last]`, the lowest and highest index of `sorted` holding that value, or `[-1, -1]` if it never appears.

**Constraints**
- `1 <= sorted.length <= 10^5`
- `1 <= targets.length <= 10^5`
- `-10^9 <= sorted[i], targets[j] <= 10^9`
- `sorted is in non-decreasing order`
