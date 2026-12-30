A puzzle asks whether a number is a whole power: given `x` and `k`, is there a whole number `m` at least `1` with `m` multiplied by itself `k` times equal to `x`?

Return that `m`, or `-1` if there is none.

**Constraints**
- `1 <= x <= 10^18`
- `2 <= k <= 60`
- `m^k must be compared with x without ever overflowing a 64-bit integer`
