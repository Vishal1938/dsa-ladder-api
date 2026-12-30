A turnstile logs each minute as busy (`1`) or quiet (`0`). An analyst wants the number of time ranges in which exactly `goal` people came through.

Count the stretches of consecutive values of `bits` whose total is exactly `goal`.

**Constraints**
- `1 <= bits.length <= 2 * 10^5`
- `bits[i] is 0 or 1`
- `0 <= goal <= bits.length`
