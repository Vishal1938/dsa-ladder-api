A ledger lists daily balances, credits as positive numbers and debits as negative ones. An auditor reads it in windows of `k` consecutive days and wants, for each window, the earliest debit in it.

Return an array with one entry per window of length `k`: the first negative value in that window, or `0` if the window holds none.

**Constraints**
- `1 <= k <= nums.length <= 2 * 10^5`
- `-10^9 <= nums[i] <= 10^9`
