An index is stored as a tree that is supposed to be a binary search tree: everything in a node's left subtree is smaller than it, everything in its right subtree is bigger, and no two values are equal. A bad insert can break that deeper down without breaking it between any parent and child.

Return `true` if the whole tree really is a binary search tree. An empty tree is one.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-2147483648 <= node value <= 2147483647`
- `values must be strictly smaller / strictly larger, so equal values are not allowed`
