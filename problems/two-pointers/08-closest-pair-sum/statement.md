A buyer wants two items from an increasing price list and will settle for the pair whose total comes nearest to `target`.

Return the two **values** `[a, b]` with `a <= b` of such a pair. If several pairs tie, prefer the one whose total is **closest** to `target`; if they are still tied, the one with the **smaller total**; and if they are still tied, the one with the **smaller `a`**. `sorted` is already in non-decreasing order and holds at least two entries.

**Constraints**
- `2 <= sorted.length <= 2 * 10^5`
- `-10^9 <= sorted[i] <= 10^9`
- `-2 * 10^9 <= target <= 2 * 10^9`
- `sorted is in non-decreasing order`
