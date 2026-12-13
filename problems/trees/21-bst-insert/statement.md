A price index is a binary search tree and a new price arrives. It must be filed without moving any node that is already there: follow the comparisons down from the root and hang the newcomer where the search for it ran out.

Return the root of the tree with `val` added as a new leaf at exactly that position. `val` is not in the tree already, and inserting into an empty tree makes it the root.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `the tree is a binary search tree with distinct values`
- `val is not already in the tree`
