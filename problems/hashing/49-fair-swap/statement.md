Two teams have scored some points each, listed in `a` and `b`. The referee will move exactly one score from `a` over to `b` and one score from `b` over to `a`, so that afterwards the two teams have the **same total**.

Return `[x, y]`, the score taken from `a` and the score taken from `b`. If several swaps work, return the one with the **smallest `x`**; if there is still a tie, the one with the **smallest `y`**. Return an empty array if no single swap can level the totals.

**Constraints**
- `1 <= a.length <= 2 * 10^5`
- `1 <= b.length <= 2 * 10^5`
- `-10^9 <= a[i], b[j] <= 10^9`
