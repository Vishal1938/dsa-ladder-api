A display is a grid of cells, each lit (`1`) or dark (`0`). You may pick any set of columns and flip every cell in them, turning lit into dark and dark into lit. A row is **plain** when, after the flipping, all of its cells read the same — all `0`s or all `1`s.

Pick the set of columns that leaves as many plain rows as possible, and return how many rows that is.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 2 * 10^5`
- `bits[r][c] is 0 or 1`
