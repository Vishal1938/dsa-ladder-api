A print shop divides every job size by a fixed batch size and rounds each one up to a whole number of batches. The total number of batches must not exceed `threshold`.

Return the smallest whole batch size for which the rounded-up totals add to at most `threshold`.

**Constraints**
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`
- `nums.length <= threshold <= 10^6`
