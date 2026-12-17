---
name: implement
description: Implement and verify a bounded change from an existing plan or ready tasks. Use for small and medium changes, including short plans kept in chat.
---

# Implement and verify

Locate the goal, agreed acceptance and working directory. Read applicable project instructions, current callers and tests. Inspect the worktree and index. Preserve prior work even in a repository without a first commit. Git staging, publishing and commits require their own task scope.

Follow the project's standards entry point to the current clauses cited by the plan (default `.peterflow/standards/`). If the plan omitted a relevant rule or the change reaches another caller, use the main index (L3) to find applicable team rules (L0), topic rules (L1) and adopted rules for the affected feature (L2). Implement their conditions and exceptions and check the corresponding behavior at its user entry point. Pending proposals and archived text are background. If there is no library, continue from the agreed plan.

## Choose the next change

For a small edit, use the short plan. For a task list, honor both phase and task dependencies and confirm that the promised inputs exist. Continue legacy flat lists in place. Check completed items against the code and its evidence. Resolve a circular prose dependency by identifying which task delivers the artifact and which task consumes it for acceptance. A plan that explicitly calls for independent phases needs that execution capability.

Separate the agreed outcome from the proposed technique. Trace a real success and failure through the user's reference or the closest relevant code.

- With a clear reference, start from its implementation. Prefer the user's chosen path for parameters and annotations, validation, call order, errors and writes. Change only what the new behavior requires. Seek another precedent for a responsibility the reference lacks. A different operation on the same data may have different rules. Call out known defects or contract conflicts separately.
- With few examples, use callers to establish inputs and results, neighboring methods for placement, names and error handling, and readers, writers and tests to locate ownership of constraints and side effects. Follow those local conventions. Fill the gap directly without importing another feature's business rules.

Before adding a check, query, abstraction or processing step, identify an input where the simpler path violates a confirmed requirement, contract or invariant. Check who owns each guarantee. Omit proposed machinery with no demonstrated gap. Honor mandatory constraints and safety boundaries. Decide ordinary implementation details from code.

If the user requests consultation before diverging, look for their decision covering the specific difference. A spec, plan and tasks repeating the same proposal cannot establish consent. Present unresolved differences and conflicts affecting behavior, permissions or persistent state together. Explain current behavior, recommendation and impact. Pause only the affected part.

Try the existing commands and options before changing shared code, builds or CI. Expand the diff only for an unmet acceptance criterion. For new limits or processing stages, check ownership and failure outcomes against [the change comparison](references/minimal-change.md). Treat line counts as estimates unless the user explicitly sets a limit. Keep code readable and report the measured diff. When the user narrows scope, adjust the diff. When asked to stop, stop writing and report the state.

When the user calls out overengineering or a departure from existing practice, recheck the entire current task for changes based on the same assumption. Address related deviations together within scope and verify the extra logic was removed, including from other layers. Honor narrower instructions.

## Verify the actual behavior

Follow the project's test convention. For a defect, reproduce the original symptom or obtain an assertion that distinguishes it. Repeat the original input after the fix and check a boundary that could disprove the fix, such as reordering the same elements for an ordering defect. For a CLI, run the real CLI and inspect exit status and output. Derive the expected result from a requirement or known example. Check that the target assertion ran. A text change may just need direct inspection.

When fixing a project's routine check, run its normal command against the valid implementation and an isolated copy reproducing the original fault. The original assertion must fail and the command must return failure in that copy.

For reusable evidence, record the working directory, input, expected and actual result, exit status and limitations. Identify the actual code, tests, contract and relevant configuration at execution time with a matching CI run, a snapshot or file digests (e.g. `shasum -a 256` before and after a run). Keep the relevant criteria separate from a task file that will receive progress updates. Rerun only checks affected by changed inputs. Historical results retain their original scope.

Reuse a prior result only if the relevant changes, entry point, assertions, environment and build still match and the assertion covers the goal. Recheck affected behavior if evidence is missing or inputs changed. Mark checks that cannot run as unverified.

## Finish in the original plan

Compare the diff with the reference or local conventions. Check the reason for each addition, omission or change in idiom. Remove incidental edits you introduced, restore straightforward reuse where possible and verify the result. Summarize necessary differences and their basis. Record a small change in the original plan or chat. For larger work, update tasks and phases only after their own acceptance holds. Link longer evidence under `verification/` if needed. Append gaps to their original tasks. Explain conflicting decisions before changing user-visible behavior.

Report completed, incomplete, unverified and blocked work, the change entry point, actual tests and Git state. Create design, reference, delivery and contract directories with their first real artifact. Continue with the existing plan and its authorized scope.
