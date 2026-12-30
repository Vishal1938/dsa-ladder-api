A seating chart is arranged so prices rise to the right along every row and rise downward along every column, but a row does not have to continue where the previous one stopped.

Return how many of the values in `targets` appear somewhere in `grid`. A value appearing more than once in `targets` is counted each time.

**Constraints**
- `1 <= rows, cols <= 1000`
- `1 <= rows * cols <= 10^5`
- `1 <= targets.length <= 10^5`
- `-10^9 <= grid[r][c], targets[j] <= 10^9`
- `every row is non-decreasing left to right`
- `every column is non-decreasing top to bottom`
