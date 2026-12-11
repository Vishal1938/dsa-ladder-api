A queue of parcels is stored as a chain, and the depot wants every parcel lighter than `x` handled before all the others, without otherwise disturbing the queue.

Return the first node of the chain rearranged so that every node with a value less than `x` comes before every node with a value of `x` or more. Inside each of the two groups the original order must be kept.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `-10^9 <= x <= 10^9`
