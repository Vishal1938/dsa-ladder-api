A surveyor has marker readings along a road and wants the `k`-th smallest separation between any two markers, where every unordered pair of positions counts once, including pairs that happen to share a reading.

Write down the distance for each of the pairs and sort those distances; return the `k`-th value.

**Constraints**
- `2 <= nums.length <= 10^5`
- `0 <= nums[i] <= 10^6`
- `1 <= k <= nums.length * (nums.length - 1) / 2`
