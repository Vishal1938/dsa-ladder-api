A till log is a chain of prices in non-decreasing order, and the same price twice in a row means the same item was scanned twice.

Return the chain with every run of equal values reduced to a single node, keeping the first node of each run.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `the chain is sorted in non-decreasing order`
