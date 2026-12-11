A seating chart is stored as a chain, and every pair of neighbours agrees to trade places.

Return the first node of the chain with each pair of adjacent nodes swapped: the first with the second, the third with the fourth, and so on. If the chain has an odd number of nodes the last one stays where it is. Do the swap by rewiring links rather than by exchanging the values between nodes.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
