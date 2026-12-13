A tree is about to be drawn on paper, each level on its own line, with every node directly above the gap between its two children as if the tree were full. The printer needs the widest line.

The width of a level is the number of positions from its leftmost node to its rightmost one, counting the empty positions in between. Return the largest width over all levels; an empty tree has width 0.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `every level's width fits in a signed 64-bit integer`
