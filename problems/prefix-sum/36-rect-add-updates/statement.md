A heat map starts at zero everywhere, `rows` by `cols` in size. Each instruction `updates[j] = [r1, c1, r2, c2, v]` adds `v` to every cell in the rectangle with corners `(r1, c1)` and `(r2, c2)`, both included.

Return the finished grid.

**Constraints**
- `1 <= rows, cols`
- `rows * cols <= 10^5`
- `1 <= updates.length <= 10^5`
- `0 <= r1 <= r2 < rows`
- `0 <= c1 <= c2 < cols`
- `-10^4 <= v <= 10^4`
