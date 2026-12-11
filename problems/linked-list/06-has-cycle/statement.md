A build system stores the steps of a pipeline as a chain, each step pointing at the step that follows it. A careless edit can make a step point back at an earlier one, and then any tool that just follows the links runs for ever.

Return `true` if following the links from `head` never ends, and `false` if it reaches a node with no next. Remembering every node you have visited answers this, but costs memory proportional to the chain; aim for a constant amount instead.

**How the test is built:** the judge turns the array of values into a chain and then, unless `pos` is `-1`, makes the
last node point back at the node at index `pos`. Your method is given only the first node; `pos` is never passed to it.

**Constraints**
- `0 <= number of nodes <= 10^5`
- `-10^9 <= node value <= 10^9`
- `-1 <= pos <= number of nodes - 1`
