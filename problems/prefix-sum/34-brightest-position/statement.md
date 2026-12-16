Lamps are placed along a very long street. Lamp `lamps[i] = [pos, radius]` lights every whole position from `pos − radius` to `pos + radius`, both ends included.

Return the position lit by the most lamps. To make the answer unique, return the smallest such position.

**Constraints**
- `1 <= lamps.length <= 2 * 10^5`
- `-10^9 <= pos <= 10^9`
- `0 <= radius <= 10^9`
- `positions can fall outside the range of an int, so use 64-bit arithmetic`
