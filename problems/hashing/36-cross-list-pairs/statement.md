Two suppliers each send a price list. A bundle is **on budget** when one item is taken from each list and the two prices add up to exactly `target`.

Count the pairs `(i, j)` with `a[i] + b[j] == target`. Two pairs are different when any index differs, even if the prices are the same.

**Constraints**
- `1 <= a.length <= 2 * 10^5`
- `1 <= b.length <= 2 * 10^5`
- `-10^9 <= a[i], b[j] <= 10^9`
- `-10^9 <= target <= 10^9`
