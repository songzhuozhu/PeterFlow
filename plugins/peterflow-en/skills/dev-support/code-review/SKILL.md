---
name: code-review
description: Review commits, working changes or files against standards and requirements. For an overall review or a search for omissions, trace affected operations across callers. Read-only by default.
---

# Review code against two sources

Fix the input before drawing conclusions. Use the requested scope and project navigation. Ask about a comparison only when alternative baselines change the answer.

- **Commits or branches.** Resolve both references to SHAs. Use `git diff A B` for a comparison of two versions, or `git diff A...B` for changes since the merge base. Record the actual relation and paths. An empty diff is a valid result.
- **Uncommitted work.** Inspect `git status --short --untracked-files=all`, the staged and unstaged diffs separately, and relevant untracked files. For a staged-only review read the index (`git show :path`). For the complete change read the effective working copy.
- **Current files.** A missing HEAD or baseline still permits a current-state review. Identify what you read and avoid attributing an introduction date. When handing off or reusing evidence, freeze applicable file content or digests.

For an overall review or a search for omissions, trace each affected operation through all relevant entry points, including unchanged callers. For shared resources, check readers, writers and recovery. Follow the same object through paired actions, reversals and relevant retries. Verify the actual target at each step. Honor explicit file limits and report consequential gaps.

For a re-review, distinguish the full change since task entry from the delta since the last reviewed version. Use the full change to assess the task and the delta to locate edits. Retain earlier conclusions only where their scope, assumptions and relevant callers still match. After a correction or contract change, reopen every affected path, including unchanged lines. Honor a delta-only request with a local verdict. Disclose any missing baseline.

**Standards.** Use the user's or project's current entry point (default `.peterflow/standards/`). Follow the main index (L3) to the applicable team rules (L0) and engineering topics (L1). If product behavior changes, trace actual callers and consult the adopted L2 rule through the feature index. Account for its scope and exceptions. Cite the governing clause, code location, trigger and consequence of each violation. Proposals, archived rules, style preferences and isolated test results do not establish policy.

**Requirements.** Take the observable result from the user's goal, specification or acceptance criteria. Trace from the diff through real callers. Use a discriminating input to identify omissions, regressions, scope expansion and boundary errors. Run a focused check when it can settle the finding. Distinguish static observations from executed checks. An agreed future feature is outside this review.

Check the design against the user’s requirements and active contracts before comparing the patch to it. Compare responsibilities with the user’s reference first. Look for another precedent for the same operation only where the reference leaves a gap. When examples disagree, check when each applies. With few examples, infer boundaries from callers, neighboring methods and data access.

Trace the same input through both paths. Compare what they reject or allow, duplicate checks and reads, extra wrappers, write order and effects after failure. Look for lost protections too. For each kind of departure, which agreed result would reuse break? A proposal repeated in a spec, task and test still has one source.

- **Standards and scope.** The actual diff, a stated constraint and a concrete cost can establish a finding even when requests succeed. Check extra reads, duplicate parsing and incidental changes. Point to the reusable code and the smallest fix that preserves necessary safeguards. Exclude personal taste.
- **Design choices.** Explain the observable difference between alternatives. Where the user requested consultation before diverging, verify the decision for each kind of departure. Flag unresolved choices supported only by proposal or task text and withhold unconditional approval.

For functional defects, establish reachability through a real entry point, a contract or runtime evidence. A fixture demonstrates behavior for the supplied input. If only the fixture supplies a critical precondition, list the missing evidence as an open question and keep it out of blocking findings. A reachable path proven by source is sufficient without a production incident.

Try to disprove each finding using upstream gates, actual call conditions and existing assertions. Drop refuted hypotheses. For re-review, input limits, extra steps, state changes, routing or replay, follow the relevant [operation example](references/operations.md).

One reviewer can cover both dimensions. When assigned by another workflow, stay within the original read-only assignment without delegating again. For a standalone review, when two reviewers are useful, authorized and supported by the host, give each a separate context with the same frozen code and the sources for their assignment. Both work read-only. Reconcile differences in input version before combining conclusions.

Give both conclusions and state whether they cover the whole change or only a subset. Rank findings by impact across both dimensions, reporting each once with its location, evidence, effect and correction. When the user requested comparison or questioned unnecessary work, explain the key differences even on a clean review. Cite the precedent, the gap and the reason to keep the change. State coverage gaps.

On re-review keep issue numbers, distinguish resolved, open and superseded findings, and list new ones. Check the original trigger and adjacent boundaries after a fix. Moving the same behavior to another layer leaves the issue open.

Report read-only by default. When authorized to fix, retain the original findings and triggering cases. Save a report only on request. Do not stage, commit or push automatically.
