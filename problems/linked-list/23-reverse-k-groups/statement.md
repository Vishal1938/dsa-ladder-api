A tape drive writes records in blocks of `k`, and every block comes back off the tape in reverse order.

Return the first node of the chain with each group of `k` consecutive nodes reversed, taking the groups from the front. If fewer than `k` nodes are left at the end, that last short group stays exactly as it is. Rewire the links; no value may move from the node holding it.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `1 <= k <= 10^5`
- `-10^9 <= node value <= 10^9`
