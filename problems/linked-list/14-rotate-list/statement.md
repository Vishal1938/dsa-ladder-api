A rota of on-call engineers is stored as a chain, and the manager pushes everybody back by `k` places: the last `k` names move to the front, keeping their order among themselves.

Return the first node of the rotated chain. `k` may be far larger than the chain, in which case the rota simply goes round more than once.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `0 <= k <= 2 * 10^9`
- `-10^9 <= node value <= 10^9`
