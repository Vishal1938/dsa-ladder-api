Cars drive along a one-way road towards a finish line at `target`, each from its own starting point and at its own steady speed. A car that catches the one ahead cannot pass; it slows to that car's speed and the two travel on as a fleet, which counts as one arrival. A car catching a fleet joins it.

Return how many fleets reach the finish. All starting positions are different.

**Constraints**
- `1 <= position.length == speed.length <= 10^5`
- `0 <= position[i] < target <= 10^6`
- `1 <= speed[i] <= 10^6`
- `the starting positions are all different`
