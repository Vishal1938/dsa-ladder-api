A builder lays out `n` towers in a row. Every tower must be at least one block high, neighbouring towers may differ by at most one block, and no more than `maxSum` blocks may be used altogether.

Return the greatest height the tower at position `index` can have.

**Constraints**
- `1 <= n <= 10^9`
- `0 <= index < n`
- `n <= maxSum <= 10^9`
- `the block counts can exceed a 32-bit integer, so use 64-bit arithmetic`
