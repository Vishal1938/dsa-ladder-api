Sensors are mounted in a ring and each reports a reading. A control panel replaces every reading by a summary of its neighbours:

- if `k` is positive, the total of the **next** `k` readings round the ring;
- if `k` is negative, the total of the **previous** `|k|` readings round the ring;
- if `k` is zero, every entry becomes `0`.

Return the panel's array.

**Constraints**
- `1 <= code.length <= 2 * 10^5`
- `-10^4 <= code[i] <= 10^4`
- `|k| < code.length`
