A share price is recorded once a day. A run of consecutive days **zigzags** when each day's move strictly reverses the one before it: up, down, up, … or down, up, down, …

Return the number of days in the longest zigzagging run. A single day counts as a run of `1`, and two equal readings side by side break any run.

**Constraints**
- `1 <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
