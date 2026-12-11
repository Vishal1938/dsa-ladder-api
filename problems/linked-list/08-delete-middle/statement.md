A delivery route is stored as a chain of stops, and the stop in the middle has closed, so the van has to drive straight past it.

Return the first node of the chain with its middle node removed. With an odd number of stops that is the node with equally many on each side; with an even number there are two middles and the second one goes. A chain of a single node becomes empty.

**Constraints**
- `1 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
