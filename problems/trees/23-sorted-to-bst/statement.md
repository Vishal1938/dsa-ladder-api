A sorted list of station codes has to be turned into a lookup tree that is as shallow as possible, so that every search takes about the same number of steps.

Build a binary search tree from the ascending values. To make the answer unique: the root of a stretch is always the element at index `(lo + hi) / 2`, which for an even number of elements is the left of the two middles. Return the root; an empty list gives an empty tree.

**Constraints**
- `0 <= sorted.length <= 10^5`
- `-10^9 <= sorted[i] <= 10^9`
- `sorted is strictly increasing`
