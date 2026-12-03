A price grid rises to the right along every row and downward along every column, but the rows do not continue where each other stopped. A buyer wants the `k`-th cheapest price overall, counting repeats separately.

Return the `k`-th smallest value in `grid`.

**Constraints**
- `1 <= rows, cols <= 300`
- `-10^9 <= grid[r][c] <= 10^9`
- `1 <= k <= rows * cols`
- `every row is non-decreasing left to right`
- `every column is non-decreasing top to bottom`
