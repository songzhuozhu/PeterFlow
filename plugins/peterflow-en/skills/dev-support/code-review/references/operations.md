# Find counterexamples by operation

Pick a relevant row. Trace a valid input from the real entry point to its effect. If the source cannot separate two outcomes, run a focused experiment and label its scope.

| Change | Trace | Example that disproves a claim |
| --- | --- | --- |
| State | Track the same object through creation, reads, writes, termination and recovery. | A read already filters deleted records, ruling out the suspected stale result. |
| Routing or paired actions | Check the selector and actual recipient in both directions, including unchanged callers. | Allocation and release both succeed but touch different pools, leaving the original quota consumed. |
| Retry or partial success | Consider an interruption after the first effect. Check saved identifiers, completed work and replay. | A result persisted under the business key is returned on replay, ruling out duplicate execution. |

Report the entry point, source of the precondition, expected and actual behavior and impact. When a test calls an internal function, check whether a caller can supply the same input.
