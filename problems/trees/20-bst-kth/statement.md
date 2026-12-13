A leaderboard is kept as a binary search tree of scores, and the organisers want the `k`-th lowest score without rebuilding anything.

Return the `k`-th smallest value in the tree, counting from 1. The tree is a valid binary search tree with all values different, and `k` is never larger than the number of nodes.

**Constraints**
- `1 <= number of nodes <= 10^5`
- `1 <= k <= number of nodes`
- `-10^9 <= node value <= 10^9`
- `the tree is a binary search tree with distinct values`
