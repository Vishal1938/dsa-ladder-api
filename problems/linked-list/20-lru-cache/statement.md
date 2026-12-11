A map viewer keeps the image tiles it has drawn recently in memory. The cache holds at most `capacity` tiles, and when a new tile arrives and the cache is full, the tile that has gone unused for the longest time is thrown away.

Implement the cache. `get(key)` returns the value stored for that key, or `-1` when the key is not in the cache. `put(key, value)` stores a value, replacing whatever that key held before. A `get` that finds its key and *every* `put` count as using that key, which makes it the most recently used one. Both operations have to take constant time, whatever the capacity is.

**Constraints**
- `1 <= capacity <= 10^5`
- `at most 2 * 10^5 calls in total`
- `1 <= key <= 10^6`
- `0 <= value <= 10^9`
