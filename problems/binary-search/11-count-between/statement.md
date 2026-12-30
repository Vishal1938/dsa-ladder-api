A weather station keeps its readings sorted, and a report asks how many readings fall inside each of many temperature bands.

Each query is `[lo, hi]` with `lo <= hi`. For every query, return how many values of `sorted` satisfy `lo <= value <= hi`.

**Constraints**
- `1 <= sorted.length <= 10^5`
- `1 <= queries.length <= 10^5`
- `-10^9 <= sorted[i] <= 10^9`
- `-10^9 <= lo <= hi <= 10^9`
- `sorted is in non-decreasing order`
