A seating grid lists a price for every seat, and the prices increase along each row and down each column.

For each entry of `queries`, return how many seats are priced at or below it.

**Constraints**
- `1 <= rows, cols <= 250`
- `1 <= queries.length <= 10^5`
- `-10^9 <= grid[r][c], queries[j] <= 10^9`
- `every row and every column of grid is in non-decreasing order`
