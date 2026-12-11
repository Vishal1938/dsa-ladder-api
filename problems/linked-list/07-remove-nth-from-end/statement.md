A download manager lists finished files as a chain, the newest at the end, and the user clears the `n`-th entry counting back from the end.

Positions from the end are counted from 1, so `n = 1` is the last node. Return the first node of the chain with that node removed, in a single pass.

**Constraints**
- `1 <= number of nodes <= 10^5`
- `1 <= n <= number of nodes`
- `-10^9 <= node value <= 10^9`
