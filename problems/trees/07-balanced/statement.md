A cache is stored as a tree, and it only stays fast while it is balanced: at every single node, the two subtrees must differ in height by at most one.

Return `true` if that holds everywhere. An empty tree is balanced. There can be 10^5 nodes, so measuring every node's two heights from scratch is far too slow.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
