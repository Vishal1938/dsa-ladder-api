The same two amounts arrive from a different device, this time with the most significant digit first, and the till still has to add them.

Each node holds one digit, most significant first, so `[2,4]` stands for 24. A chain may begin with nodes holding `0`; those are leading zeros and do not change the value. Return the sum in the same form and with no leading zeros of its own, so the first node is not `0` unless the sum is `0` and the answer is the single node `[0]`.

**Constraints**
- `1 <= number of nodes in each chain <= 10^5`
- `0 <= node value <= 9`
