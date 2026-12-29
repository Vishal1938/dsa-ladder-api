A surveyor has the coordinates of some markers on a flat site, given as `[x, y]`. A **sighting** is an ordered triple of three different markers `(i, j, k)` in which marker `i` stands exactly as far from marker `j` as it does from marker `k`.

Return the number of sightings. The triples are ordered, so `(i, j, k)` and `(i, k, j)` count separately. Two markers may sit at the same spot.

**Constraints**
- `1 <= points.length <= 2000`
- `points[i].length == 2`
- `-10^4 <= points[i][0], points[i][1] <= 10^4`
