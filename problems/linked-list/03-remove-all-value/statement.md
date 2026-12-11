A weather station writes its readings into a chain, one node per reading. One of its sensors is broken and always reports the same number, so every reading it produced has to go.

Return the first node of the chain with every node whose value is `val` removed. The surviving nodes keep their order.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `-10^9 <= val <= 10^9`
