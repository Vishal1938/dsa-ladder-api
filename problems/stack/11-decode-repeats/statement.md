A label printer accepts a shorthand where a number in front of brackets repeats whatever is inside them, and such groups may sit inside one another.

Return the text `s` stands for. For example `3[a]` is three a's, and `2[a3[b]]` repeats "abbb" twice.

**Constraints**
- `1 <= s.length <= 10^5`
- `s consists of lowercase English letters, digits and the characters [ ]`
- `every repeat count is between 1 and 300`
- `the decoded text is at most 10^5 characters`
- `the brackets are always balanced and every [ is preceded by a count`
