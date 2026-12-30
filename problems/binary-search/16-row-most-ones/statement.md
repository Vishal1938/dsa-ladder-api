A seating chart marks each seat as empty (`0`) or taken (`1`), and every row fills from the far end, so each row reads as a block of `0`s followed by a block of `1`s.

Return `[row, taken]` for the row holding the most taken seats, where `taken` is how many that is. If several rows hold equally many, return the **smallest** row index.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 2 * 10^5`
- `grid[r][c] is 0 or 1`
- `every row is a block of 0s followed by a block of 1s`
