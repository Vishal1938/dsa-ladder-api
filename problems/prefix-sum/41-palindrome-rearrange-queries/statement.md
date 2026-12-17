A puzzle magazine asks whether a stretch of letters could be shuffled into a word that reads the same both ways. Each question `queries[j] = [l, r]` asks about `s[l..r]`, both ends included.

Return an array `answer` where `answer[j]` says whether the letters of that stretch can be rearranged into a palindrome.

**Constraints**
- `1 <= s.length <= 2 * 10^5`
- `s consists of lowercase English letters`
- `1 <= queries.length <= 2 * 10^5`
- `0 <= l <= r < s.length`
