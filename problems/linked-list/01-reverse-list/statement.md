A podcast app keeps a listening queue as a chain: every episode holds a link to the one that plays after it. The user asks for the queue to play in the opposite order.

Return the first node of the reversed chain. Rewire the links rather than copying the values out — the whole job needs only a constant amount of extra memory.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
