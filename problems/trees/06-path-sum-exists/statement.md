A delivery network is a tree of legs, each with a cost, and a customer has a budget they want to spend exactly, ending at a depot. Depots are the leaves.

Return `true` if some path from the root down to a leaf has values adding up to exactly `target`. An empty tree has no such path.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `-10^9 <= target <= 10^9`
