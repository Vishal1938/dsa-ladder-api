An audit follows chains of transfers down a tree of accounts. A chain may start at any account and must keep going downwards, and the auditors want to know how many such chains move exactly `target` in total.

Count the downward paths — any node down to any of its descendants, including single nodes — whose values add up to `target`. There can be 10^5 accounts, so trying every start separately is too slow.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-1000 <= node value <= 1000`
- `-10^9 <= target <= 10^9`
- `the count can exceed what an int holds`
