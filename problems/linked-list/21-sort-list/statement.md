A log viewer reads entries as a chain in the order they happened to arrive and has to show them smallest first.

Return the first node of the chain sorted into non-decreasing order. The chain can hold 200000 nodes, so the work has to be O(n log n); anything that compares every pair is far too slow.

**Constraints**
- `0 <= number of nodes <= 2 * 10^5`
- `-10^9 <= node value <= 10^9`
