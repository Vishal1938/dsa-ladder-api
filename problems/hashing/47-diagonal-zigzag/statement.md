A scanner reads a grid along its anti-diagonals, alternating direction. It starts at the top-left cell and travels **up and to the right**; on the next diagonal it travels **down and to the left**; and so on, turning on every diagonal.

Return the grid's values in the order the scanner reads them.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 4 * 10^5`
- `-10^9 <= grid[r][c] <= 10^9`
