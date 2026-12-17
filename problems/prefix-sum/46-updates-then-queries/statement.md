A stock sheet has `n` lines, all starting at zero. First every instruction `updates[j] = [l, r, v]` adds `v` to lines `l` to `r`, both included. Only then is each question `queries[j] = [l, r]` asked, for the total of lines `l` to `r`.

Return an array `answer` where `answer[j]` is the answer to question `j`.

**Constraints**
- `1 <= n <= 2 * 10^5`
- `1 <= updates.length <= 2 * 10^5`
- `1 <= queries.length <= 2 * 10^5`
- `0 <= l <= r < n`
- `-10^4 <= v <= 10^4`
