A single processor takes jobs as they arrive. Whenever it is free it starts the shortest job that has already arrived, runs it to completion without interruption, and if nothing has arrived it waits for the next one.

`tasks[i]` is `[arrival, duration]`. Return the positions of the jobs in the order they are started. To make the answer unique, when several waiting jobs have the same duration the one with the smaller position starts first.

**Constraints**
- `1 <= tasks.length <= 10^5`
- `1 <= arrival, duration <= 10^9`
- `the clock can run past what an int holds`
