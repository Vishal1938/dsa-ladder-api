A quiz asks which two card values add up to a given total. Cards may be repeated in the pack, but an answer is about **values**, so the same pair of values must not be listed twice.

Return every distinct pair `[a, b]` with `a <= b` and `a + b == target`, sorted by `a` increasing. The input arrives in no particular order.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `-2 * 10^9 <= target <= 2 * 10^9`
