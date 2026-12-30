A leaderboard lists distinct scores from highest to lowest. A lookup service is asked where particular scores sit.

For each entry of `targets`, return its index in `desc`, or `-1` if that score is not on the board. `desc` is in strictly decreasing order.

**Constraints**
- `1 <= desc.length <= 2 * 10^5`
- `1 <= targets.length <= 10^5`
- `-10^9 <= desc[i], targets[j] <= 10^9`
- `desc is in strictly decreasing order`
