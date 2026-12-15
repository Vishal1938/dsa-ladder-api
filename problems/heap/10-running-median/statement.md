A monitoring dashboard shows the median response time over everything measured so far, updated as each new measurement arrives.

Implement the class: `addNum` records a measurement and `findMedian` returns the median of everything recorded — the middle value when there is an odd number of them, and the mean of the two middle values when there is an even number. `findMedian` is only ever called after at least one `addNum`.

**Constraints**
- `at most 10^5 calls in total`
- `-10^5 <= num <= 10^5`
- `findMedian is only called once at least one number has been added`
- `an answer within 10^-5 of the correct median is accepted`
