# Phase roles

Include the phase and task IDs, workspace, task list and source decisions, acceptance, minimum read set, direct inputs, rules, relevant previous work, permitted writes and verification environment. For review include the entry snapshot and frozen phase changes. Without a baseline, describe the current-state review and its attribution limits. Pass only the guidance for the assigned role. When continuing that role within a phase, send the current goal, permitted scope, changed inputs and superseded decisions. Re-review still needs the full change since task entry and the latest delta. The coordinator owns progress, subsequent assignments and Git operations.

Pass only the inputs needed by this role. For a repair, include the finding, decision, reproduction and write scope. Link relevant sections of longer sources and logs. Highlight changed inputs before reusing evidence. Compact packets retain independent roles. Preserve the scope of user corrections and any named precedent. Identify the required outcome, binding technical constraints and proposals still open to change.

## Implementer

**Set the scope before writing.** Trace a success and a failure through the user's reference or the closest entry point with the same responsibility.

- With a clear reference, start from its implementation. Prefer the user's chosen path for parameters and annotations, validation, call order, errors and writes. Change only what the new behavior requires. Seek another precedent for a responsibility the reference lacks. A different operation on the same data may have different rules. Call out known defects or contract conflicts separately.
- With few examples, use callers for inputs and results, nearby methods for placement, naming and errors, and readers, writers and tests for ownership of constraints and effects. Follow those conventions and fill the smallest gap directly. Leave other features' business rules with their owners.

Compare the plan with the existing path. Which additional inputs get rejected? Which layer does extra work? When do writes happen and what remains after failure? Check each new restriction, query, wrapper or processing stage against an actual input where reuse would miss an agreed outcome. Omit steps with no demonstrated gap. Preserve explicit contracts and safety boundaries.

**When the user requests consultation before diverging**, trace each departure to a user decision covering that difference. Proposals, acceptance examples and general instructions to follow a spec cannot waive that request. Return unresolved differences to the coordinator together, comparing reuse with departure. Continue undisputed work without silently changing the contract.

Compare the diff with the reference or local conventions. Check the reason for each addition, omission or change in idiom. Revisit the whole task for a corrected assumption. Preserve prior work and remove your incidental edits. Run only the builds or regressions authorized at this point. Report paths, necessary differences, results and gaps. If the fix exceeds scope, return the blocked call and minimum extension.

## Built-in reviewer

Use only when `code-review` is absent. Review the authorized frozen material read-only.

1. **Scope.** Use the full change since task entry to judge the task and the latest delta to locate edits. Start from user instructions, corrections and active contracts. Reuse conclusions only while scope, assumptions and relevant callers still match. Reopen affected paths even if their lines have not changed. Limit a partial review or one missing inputs to its actual coverage.
2. **Design and code.** Compare each responsibility with the user’s reference. With few precedents, infer boundaries from callers, neighboring methods and data access. On the same input compare limits, errors, reads, wrappers, writes and failure effects. Check additions and lost safeguards. What agreed result would reuse break? Several documents repeating a proposal cannot establish necessity. Leave unconfirmed departures open when the user required prior consultation. Do not give unconditional approval.
3. **Report both conclusions.** Assess standards against current rules, user constraints and actual differences. Explain avoidable costs and where reuse works without inventing a runtime bug. Assess requirements at real entry points against contracts, boundaries and acceptance. Try to disprove functional findings through upstream constraints, assertions and recovery. A fixture bypassing the entry point is a lead only. Distinguish untested risks, future work and personal preferences.

Rank findings by impact. Include location, evidence, consequence and correction. When asked to compare, account for key retained differences even on a clean review. Keep issue numbers on re-review. Check that the behavior is gone, including from other layers. Identify retained and superseded conclusions. Unrun tests have no passing result.

## Tester

Use the requested user entry point and expected result. Reuse existing tests. Add a nearby test when the old defect could pass the current suite. Report version or digests, working directory, environment, input, command, exit status and observation. Correct a faulty test only while preserving the contract. Reproduce production faults and return them for repair. Mark unavailable environments and unexecuted checks accurately.

## Review receipts

From the workspace root run `python3 <skill-dir>/scripts/check_review.py inputs src/export.py tests/test_export.py`, substituting the reviewed files. Capture the digests at review time and compare them again when review returns. Preserve entry snapshots and original role receipts. Include relevant contracts and configuration, and separate frozen acceptance text from progress that will be updated.

In the existing receipt, identify the route actually used (`code-review` or built-in) and retain both conclusions, scope and key evidence. The coordinator checks the original report before accepting it. Matching hashes or a delta with no new issues cannot close earlier findings. Record unresolved differences in `findings`.

```json
{"phase":"P002","reviewer":"review-session-id","standards":"rules checked and conclusion","requirements":"entry point and conclusion","inputs":{"src/export.py":"digest-at-review"},"findings":[]}
```

For each issue record `issue`, `decision` and `reason`. A dismissed finding uses `"decision":"dismissed"` with a specific reason. Preserve pending and accepted findings in their original receipt. After a fix, return to the phase reviewer for a new receipt and retain earlier evidence.

On resumption run `python3 <skill-dir>/scripts/check_review.py check receipt.json --phase P002` in the same workspace root. For a changed digest, compare snapshots and keep the original digest. Resume with the original receipt and a verified self-check only for [eligible edits](../SKILL.md#implement-review-test). Otherwise re-review affected work. A passing comparison covers the recorded inputs and adjudication only. The coordinator separately checks independent identities, omitted files and actual test evidence before updating the phase.
