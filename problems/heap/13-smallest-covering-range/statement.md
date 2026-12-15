Several sensors each report a sorted list of times at which they fired. An inspector needs the shortest time window that contains at least one reading from every sensor.

Return that window as `[start, end]`. To make the answer unique, among windows of equal width return the one with the smaller start. Every list is sorted ascending and non-empty.

**Constraints**
- `1 <= lists.length <= 10^4`
- `each list holds at least one value`
- `the lists hold at most 2 * 10^5 values in total`
- `each list is sorted in non-decreasing order`
- `-10^9 <= values <= 10^9`
