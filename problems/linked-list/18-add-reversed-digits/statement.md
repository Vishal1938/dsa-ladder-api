A till adds two amounts that arrive digit by digit, units first, because that is the order its adding hardware wants them in.

Each node holds one digit, least significant first, so `[4,2]` stands for 24. A chain may end in nodes holding `0`; those are leading zeros of the number and do not change its value. Return the sum in the same form and with no leading zeros of its own, so the last node is not `0` unless the sum is `0` and the answer is the single node `[0]`.

**Constraints**
- `1 <= number of nodes in each chain <= 10^5`
- `0 <= node value <= 9`
