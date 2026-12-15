A team of `k` people is picked from a pool. Each person has an output figure and a reliability figure, and the team's score is the sum of the chosen outputs multiplied by the smallest reliability among them.

Choose exactly `k` positions and return the largest score obtainable. `a` holds the outputs and `b` the reliabilities.

**Constraints**
- `1 <= k <= a.length <= 10^5`
- `a.length == b.length`
- `1 <= a[i], b[i] <= 10^5`
- `the score can exceed what an int holds`
