A workshop hires exactly `k` workers under two rules: every hired worker is paid in proportion to how much work they do, using the same rate for all of them, and nobody is paid less than the minimum they asked for.

Worker `i` does `quality[i]` units of work and will not work for less than `wage[i]`. Return the smallest total pay that satisfies both rules.

**Constraints**
- `1 <= k <= quality.length <= 10^5`
- `quality.length == wage.length`
- `1 <= quality[i], wage[i] <= 10^4`
- `an answer within 10^-5 of the correct total is accepted`
