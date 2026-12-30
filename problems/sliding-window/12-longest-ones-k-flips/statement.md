A production line records each item as good (`1`) or faulty (`0`). You may repair at most `k` faulty items, and you want the longest unbroken run of good items you can end up with.

Return the length of the longest stretch of `bits` containing at most `k` zeros.

**Constraints**
- `1 <= bits.length <= 2 * 10^5`
- `bits[i] is 0 or 1`
- `0 <= k <= bits.length`
