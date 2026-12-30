A quality inspector looks at runs of consecutive readings and keeps the runs whose **largest** reading falls inside an allowed band, both ends included.

Return how many runs have a largest reading of at least `lo` and at most `hi`.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= lo <= hi <= 10^9`
