A trading screen reports, for each new daily price, the span: how many days up to and including today the price has been no higher than today's.

Implement `next`, which takes today's price and returns today's span. Prices arrive one per call, in order.

**Constraints**
- `at most 2 * 10^5 calls to next`
- `1 <= price <= 10^5`
