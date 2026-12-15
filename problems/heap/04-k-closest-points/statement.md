A delivery hub at the origin wants the `k` nearest drop-off sites from its list of coordinates.

Return those `k` sites. To make the answer unique, order it by squared distance from the origin ascending, then by `x` ascending, then by `y` ascending.

**Constraints**
- `1 <= k <= points.length <= 10^5`
- `-10^4 <= points[i][0], points[i][1] <= 10^4`
- `points[i] has exactly two values, x and y`
