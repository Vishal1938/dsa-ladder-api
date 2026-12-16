A spreadsheet holds a grid of numbers. Each question `queries[j] = [r, c1, c2]` asks for the total of row `r` from column `c1` to column `c2`, both ends included.

Return an array `answer` where `answer[j]` is that total.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 2.5 * 10^5`
- `1 <= queries.length <= 10^5`
- `-10^4 <= grid[r][c] <= 10^4`
- `0 <= r < rows`
- `0 <= c1 <= c2 < cols`
