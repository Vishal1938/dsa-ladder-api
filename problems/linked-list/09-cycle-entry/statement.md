A spreadsheet's formulas form a chain of cells, each one reading the cell after it. If the chain loops, recalculation never finishes, and the user wants to be shown the cell where the loop closes — the first cell that is visited twice.

All the values in the chain are different and all of them are positive. Return the value of the node the last link points back at, or `-1` if the chain simply ends. A constant amount of extra memory is enough.

**How the test is built:** the judge turns the array of values into a chain and then, unless `pos` is `-1`, makes the
last node point back at the node at index `pos`. Your method is given only the first node; `pos` is never passed to it.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `1 <= node value <= 10^9`
- `the node values are all different`
- `-1 <= pos <= number of nodes - 1`
