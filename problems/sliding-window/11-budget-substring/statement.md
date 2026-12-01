A printer can nudge a letter along the alphabet, and moving one letter by one place costs one unit. You want to make some stretch of `s` read exactly like the matching stretch of `t`, spending no more than `budget`.

The two strings have the same length. Changing `s[i]` into `t[i]` costs the gap between the two letters in the alphabet. Return the length of the longest stretch you can afford to convert.

**Constraints**
- `1 <= s.length <= 2 * 10^5`
- `t.length == s.length`
- `0 <= budget <= 10^6`
- `s and t consist of lowercase English letters`
