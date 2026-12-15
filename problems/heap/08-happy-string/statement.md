A florist arranges three kinds of flower in a long row for a window display, and three of the same kind side by side looks wrong.

You have `a` flowers of kind `a`, `b` of kind `b` and `c` of kind `c`, and need not use them all. Return the longest row with no three equal neighbours. To make the answer unique, always take the kind with the most flowers left, unless placing it would make three in a row, in which case take the next best; on equal counts take `a` before `b` before `c`.

**Constraints**
- `0 <= a, b, c <= 100`
