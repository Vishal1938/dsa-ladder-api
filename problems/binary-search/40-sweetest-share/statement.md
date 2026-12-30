A bar of chocolate is made of chunks of differing sweetness in a row. Making `cuts` cuts between chunks leaves `cuts + 1` consecutive pieces, and you must take the piece whose total sweetness is **least**.

Choose the cuts so that the piece you end up with is as sweet as possible, and return its total sweetness.

**Constraints**
- `1 <= sweetness.length <= 10^5`
- `1 <= sweetness[i] <= 10^4`
- `0 <= cuts < sweetness.length`
