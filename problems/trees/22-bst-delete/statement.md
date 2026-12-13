A booking system keeps its slots in a binary search tree and one slot is cancelled.

Remove the node holding `key` and return the root. A leaf simply goes; a node with one child is replaced by that child. To make the answer unique, a node with two children takes the value of its in-order successor — the smallest value in its right subtree — and that successor is then deleted from the right subtree. If `key` is not in the tree, nothing changes.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `the tree is a binary search tree with distinct values`
