A depot runs several buses. Each bus takes the same number of minutes for every trip it makes, given by its entry in `tripTimes`, and starts its next trip the moment one finishes. The buses all run at once.

Return the least number of minutes after which the buses have completed at least `trips` trips between them.

**Constraints**
- `1 <= tripTimes.length <= 10^5`
- `1 <= tripTimes[i] <= 10^7`
- `1 <= trips <= 10^7`
- `the answer can exceed a 32-bit integer, so use 64-bit arithmetic`
