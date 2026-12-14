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

**Standards.** Use the user's or project's current entry point (default `.peterflow/standards/`). Follow the main index (L3) to the applicable team rules (L0) and engineering topics (L1). If product behavior changes, trace actual callers and consult the adopted L2 rule through the feature index. Account for its scope and exceptions. Cite the governing clause, code location, trigger and consequence of each violation. Proposals, archived rules, style preferences and isolated test results do not establish policy.

**Requirements.** Take the observable result from the user's goal, specification or acceptance criteria. Trace from the diff through real callers. Use a discriminating input to identify omissions, regressions, scope expansion and boundary errors. Run a focused check when it can settle the finding. Distinguish static observations from executed checks. An agreed future feature is outside this review.

Establish reachability through a real entry point, a contract or runtime evidence. A fixture demonstrates behavior for the supplied input. If only the fixture supplies a critical precondition, list the missing evidence as an open question and keep it out of blocking findings. A reachable path proven by source is sufficient without a production incident.

Try to disprove each finding using upstream gates, actual call conditions and existing assertions. Drop refuted hypotheses. For state changes, routing or replay, follow the relevant [operation example](references/operations.md).

One reviewer can cover both dimensions. When two reviewers are useful and authorized, give each a separate context with the same frozen code and the sources for their assignment. Both work read-only. Reconcile differences in input version before combining conclusions.

Report each dimension separately with its evidence and coverage gaps. Rank findings by impact and number them consecutively across both dimensions. Give shared findings one number and retain it on review. Include location, evidence for the trigger, consequence and correction. When asked to fix an issue, rerun the triggering case on the changed input. Identify closed, remaining and new findings. Save a report only when requested.
