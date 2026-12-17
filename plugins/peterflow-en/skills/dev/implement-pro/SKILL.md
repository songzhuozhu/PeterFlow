---
name: implement-pro
description: Execute a large change in phases. Reuse separate implementation, review and test contexts within each phase, deliver by task and resume from evidence. Verify the combined result.
---

# Execute a phase

The coordinator owns the original task list and acceptance. Each phase is one execution unit. Start fresh by phase, reuse the same agent for each role within that phase and deliver by task. Honor user review stops and test timing. Keep existing unit IDs (including U numbers), tasks and evidence. Start from the goal, design, permitted workspace, applicable standards, acceptance conditions and each phase's inputs, write boundaries and dependencies. Fill missing facts in the existing list. Honor narrower user scope.

## Set up the phase

Inspect the worktree, index and existing work. Use entry snapshots to distinguish prior uncommitted changes from this phase, including in repositories without a HEAD. Keep Git publishing and staging outside the workflow unless authorized. Create only artifact directories the phase needs. Store compact receipts under the original tasks or link longer evidence, for example `verification/P001.md`.

Choose a ready phase after checking actual predecessor outputs. Use [the role guide](references/roles.md) to select the material each assignee needs, including applicable current clauses and their exceptions. If installed, `context-handoff` can attach that material to the assignment. Start the implementer, reviewer and tester in separate contexts when each role is first needed. Start with empty history when supported and pass only relevant inputs. Keep the same role holders for later tasks, corrections and reruns in that phase. Defer the tester until testing is due. Start fresh roles in the next phase. Never swap roles.

Record agent identities in the original task list. Send updates to an active agent or resume the same agent with a follow-up after its turn ends. Replace only an agent the host cannot resume, one missing essential context that cannot be recovered or one that repeatedly misunderstands a correction. Pass on confirmed decisions and unresolved issues. A user request for a separate opinion or a reversed premise exposing a blind spot can justify another independent, read-only review.

Serialize writes, including background jobs. Before changing roles, verify the previous writer has stopped writing and its background writes have finished. An agent may remain available for follow-up. Waiting alone does not prove writes have stopped. Freeze inputs during read-only review. If independent agents are unavailable, preserve progress, give the user a minimal packet for a fresh session and report the blocked role. A change of role inside one chat cannot provide independent evidence.

Check that the assignee can locate the workspace, scope, entry point and acceptance basis. Pass through the user's reference, restrictions and latest corrections intact. If the user wants consultation before departing from a precedent, compare paths before dispatch. Assign only confirmed or unaffected work. A step in an earlier plan cannot supply the requested approval. Leave routine technical choices to the implementer. Resume at the first gap in verified receipts.

## Implement, review, test

1. Capture entry state for the allowed paths. Have the implementer deliver the specific tasks and run only builds and checks authorized at this point. Compare actual writes to the snapshot and the authorization. Pass applicable [minimal-change criteria](references/minimal-change.md) to the relevant roles for new limits, extra reads or writes, abstractions, dependencies, settings, fallbacks, documentation or test infrastructure.
2. Once writing has stopped, freeze the changes and relevant requirements, tests and standards. Have the phase’s independent, read-only reviewer assess both documented standards and required behavior. Record identities, scope, inputs and conclusions in the [review receipt](references/roles.md#review-receipts). Include the full change since task entry, user instructions and corrections. For re-review also include the delta from the last reviewed version and open findings. A partial verdict cannot clear the full task.

   For each initial review and re-review, the coordinator selects one route from the current host’s skill list and names it in the read-only assignment.

   - When `code-review` is installed, pass its actual entry point to the phase reviewer. Use `code-review` directly within that assignment. Skip the built-in review and do not delegate again.
   - When it is absent, use the [built-in reviewer](references/roles.md#built-in-reviewer) directly. No extra installation is needed.

   If the selected route fails to run, report why and leave the review incomplete without switching routes.

3. Adjudicate each finding. Record a reason for dismissal. Group accepted fixes for the same implementer and return affected work to the same reviewer. Unresolved behavioral decisions block the affected acceptance. Once review has passed with no open findings, the implementer may self-check ordinary comment or formatting changes that leave behavior intact. Keep the original receipt, record the delta and include it in the next necessary review. Contract changes, generated artifacts and explicit requests for independent review still require review.
4. Honor review stops. Record deferred checks and their timing in the original task and keep them unverified. When testing is due, give the phase’s independent tester the real entry point, expected outcomes and risks. Keep test builds, runs and retries with that tester. Run applicable tests and add missing assertions within the allowed paths. Return product failures with reproduction evidence to the coordinator for repair and affected review. Follow a requested test-first order and keep the final verification independent. Use appropriate checks for a documentation phase.
5. Verify assertion reach, test inputs and actual outcomes. Mark a phase complete only when implementation, review decisions and required tests all hold. Record an implementation without required evidence as unverified, a known failure as incomplete and unavailable prerequisites as blocked with a release condition.

The coordinator handles scope changes. When the user flags overengineering or deviation from a reference, revisit the entire current task and prior review decisions that depend on the corrected assumption. Group related fixes for repair and re-review within scope. Preserve unaffected conclusions. Trace the first failing caller before expanding a fix. Stop affected writers before reassigning narrowed work. A user stop ends dispatch and active writes.

## Resume and close

At interruption, record the last verified role, receipts, findings and next action in the original task. On resumption, verify all foreground and background writes have stopped. Compare the original reviewed inputs, current code, contracts, tests and environment. The bundled [receipt checker](scripts/check_review.py) can compare recorded files. Inspect new or deleted files separately. An update to a progress note should not invalidate unrelated evidence.

Recheck review stops and test timing before resuming. If only testing is missing, run it when due. Compare changed inputs to their snapshots and verify any self-check exception above. Retain only conclusions whose scope and assumptions still hold. For re-review, give the phase reviewer the full change and point out the latest edits. When a receipt or identity cannot be verified, obtain the missing evidence. Give successors and the final phase the revised scope of pending verification.

Exercise the combined feature in the final phase through its actual user entry point. Record when, where and how it ran, the input, actual behavior and limits. Before closing the phase, confirm all assignments and background jobs have finished. Report per-phase status, both review conclusions, test outcomes, outstanding work, evidence and Git state.
