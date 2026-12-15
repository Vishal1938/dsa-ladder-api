A travel site pairs one outbound flight with one return flight, each list already sorted by price, and shows the `k` cheapest combinations.

Return the `k` pairs with the smallest sums as `[value from a, value from b]`. To make the answer unique, order them by sum ascending, then by the position in `a` ascending, then by the position in `b` ascending. Both lists are sorted ascending, and `k` never exceeds the number of pairs.

**Constraints**
- `1 <= a.length, b.length <= 10^5`
- `-10^9 <= a[i], b[i] <= 10^9`
- `a and b are sorted in non-decreasing order`
- `1 <= k <= 10^4 and k <= a.length * b.length`
