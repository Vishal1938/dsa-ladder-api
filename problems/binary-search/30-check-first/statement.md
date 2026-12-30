A keeper has several piles of feed and a fixed number of hours. In one hour she takes `speed` units from a single pile; if that pile holds less than `speed`, she finishes it and the hour is still used up.

Return `true` if every pile can be cleared within `hours` hours at that speed.

**Constraints**
- `1 <= piles.length <= 2 * 10^5`
- `1 <= piles[i] <= 10^9`
- `1 <= hours <= 10^9`
- `1 <= speed <= 10^9`
- `the total of the hours needed can exceed a 32-bit integer, so use 64-bit arithmetic`
