A news reader keeps one chain of articles per source, each already sorted by timestamp, and wants to show a single chain in timestamp order.

Return the first node of one sorted chain holding every node of every input chain. Some of the chains may be empty, and so may `lists` itself. There can be 20000 chains, so merging them one after another is too slow.

**Constraints**
- `0 <= lists.length <= 2 * 10^4`
- `the chains hold at most 2 * 10^5 nodes in total`
- `each chain is sorted in non-decreasing order`
- `-10^9 <= node value <= 10^9`
