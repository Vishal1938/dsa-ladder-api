A proof-reading macro removes two neighbouring copies of the same letter when one is a capital and the other is not, like `a` next to `A`. It repeats until no such neighbours remain, and removing a pair can create a new one.

Return the string that remains. Two copies in the same case do **not** cancel.

**Constraints**
- `1 <= s.length <= 10^5`
- `s consists of English letters, upper and lower case`
