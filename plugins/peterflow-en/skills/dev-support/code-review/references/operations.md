# Find counterexamples by operation

Use the applicable rows. Trace inputs the real entry point can receive through both paths. Run an authorized focused experiment only when source alone cannot distinguish outcomes. State its limits.

| Change | Trace | Example that disproves a claim |
| --- | --- | --- |
| Input limits | Separate client batching, framework binding and server responsibilities. Compare rejection and error timing. | A client batch size of 20 does not establish that the server should reject item 21. Keep a limit required by the server contract. |
| Extra steps | Identify what would fail without a new query, preflight or wrapper. | If per-item writes already roll back together, preflight needs another reason. Database rollback alone cannot reverse an irreversible external effect on the first item. |
| Re-review | Compare the initial, last reviewed and current behavior across layers. | Removing a restriction from the request type leaves the issue open if the handler still rejects the same input. |
| State | Track the same object through creation, reads, writes, termination and recovery. | A read already filters deleted records, ruling out the suspected stale result. |
| Routing or paired actions | Check the selector and actual recipient in both directions, including unchanged callers. | Allocation and release both succeed but touch different pools, leaving the original quota consumed. |
| Retry or partial success | Consider an interruption after the first effect. Check saved identifiers, completed work and replay. | A result persisted under the business key is returned on replay, ruling out duplicate execution. |

Report the entry point, source of the precondition, expected and actual behavior and impact. When a test calls an internal function, check whether a caller can supply the same input.
