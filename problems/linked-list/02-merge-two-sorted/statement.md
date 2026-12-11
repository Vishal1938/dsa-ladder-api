Two support queues are each already sorted by ticket priority, smallest first, and the team would rather work through a single queue.

Return the first node of one sorted chain holding every node of both. When the two front nodes have the same value, take the one from `a` first, so a node of `a` always comes before an equally urgent node of `b`.

**Constraints**
- `0 <= number of nodes in each chain <= 10^5`
- `-10^9 <= node value <= 10^9`
- `a and b are each sorted in non-decreasing order`
