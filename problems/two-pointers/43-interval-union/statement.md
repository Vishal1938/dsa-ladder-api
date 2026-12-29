Two engineers each hand in a list of the periods they are on call, written as `[start, end]` with both ends included. Within one list the periods are sorted and never touch each other.

Return the combined cover as few sorted, separate periods: periods that overlap **or merely touch** are reported as one, so `[1, 3]` and `[3, 5]` become `[1, 5]`, while `[1, 3]` and `[4, 5]` stay apart.

**Constraints**
- `1 <= a.length <= 10^5`
- `1 <= b.length <= 10^5`
- `0 <= start <= end <= 10^9`
- `within each list the periods are sorted by start and do not overlap or touch`
