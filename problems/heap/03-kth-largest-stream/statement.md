A game shows the `k`-th best score on a board that updates as results come in. The board starts with the scores already recorded, and every new result has to be answered straight away.

Implement the class: the constructor takes `k` and the scores so far, and `add` records one more score and returns the `k`-th largest of everything seen, repeats counting separately. The starting list holds at least `k - 1` scores, so by the time any `add` returns there are always at least `k` scores in the stream.

**Constraints**
- `1 <= k <= 10^5`
- `k - 1 <= nums.length <= 10^5`
- `at most 10^5 calls to add`
- `-10^9 <= nums[i], val <= 10^9`
