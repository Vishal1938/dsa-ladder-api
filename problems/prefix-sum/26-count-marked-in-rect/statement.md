A seating plan marks each seat as taken (`'#'`) or free (`'.'`). Each question `queries[j] = [r1, c1, r2, c2]` names a block of seats by its top-left and bottom-right corners, both included.

Return an array `answer` where `answer[j]` is how many seats in block `j` are taken.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 2.5 * 10^5`
- `grid[r][c] is '#' or '.'`
- `1 <= queries.length <= 10^5`
- `0 <= r1 <= r2 < rows`
- `0 <= c1 <= c2 < cols`
