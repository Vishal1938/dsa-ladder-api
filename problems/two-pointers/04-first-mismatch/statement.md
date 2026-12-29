A tester checks whether a code reads the same both ways, and when it does not, the report has to say where the symmetry first fails.

Walk one pointer in from each end. Return the index `i`, counted from the left, of the first pair where `s[i]` and `s[s.length - 1 - i]` differ. Return `-1` if the whole string reads the same in both directions.

**Constraints**
- `1 <= s.length <= 2 * 10^5`
- `s consists of lowercase English letters`
