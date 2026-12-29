A cipher club counts two words as **close** when one can be turned into the other using these two moves, each as often as you like:

- swap the letters at any two positions;
- pick two letters and swap their identities everywhere at once, so that every `x` becomes a `y` and every `y` becomes an `x`.

Return `true` if `a` and `b` are close, otherwise `false`.

**Constraints**
- `1 <= a.length <= 2 * 10^5`
- `1 <= b.length <= 2 * 10^5`
- `a and b consist of lowercase English letters`
