A search service collects already-sorted result pages from thousands of shards and has to present one sorted list.

Return every value from every list in one non-decreasing array. Some lists may be empty, and so may `arrays` itself. There can be 10^4 lists, so folding them together one after another is too slow.

**Constraints**
- `0 <= arrays.length <= 10^4`
- `the lists hold at most 2 * 10^5 values in total`
- `each list is sorted in non-decreasing order`
- `-10^9 <= values <= 10^9`
