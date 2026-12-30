A broadcaster must buy two advertising blocks of exactly `k` consecutive slots each, and the two blocks may not share a slot. Each slot has an audience figure, which may be negative where the slot costs more than it earns.

Return the largest combined audience the two blocks can reach.

**Constraints**
- `2 <= nums.length <= 2 * 10^5`
- `1 <= k`
- `2 * k <= nums.length`
- `-10^9 <= nums[i] <= 10^9`
