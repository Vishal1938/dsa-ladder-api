A gene-matching tool stores a strand as a chain of codes and needs to know whether the strand reads the same in both directions.

Return `true` if the values read the same forwards and backwards. An empty chain counts as reading the same both ways. Copying the values into an array makes this easy; try instead to do it with a constant amount of extra memory, rewiring part of the chain as you go.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
