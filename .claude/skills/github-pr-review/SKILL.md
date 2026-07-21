---
name: github-pr-review
description: Fetch an open GitHub pull request's diff, review it for correctness bugs and simplification opportunities, and post the findings as a real review on GitHub via gh. Use when asked to review a PR, or automatically after github-pr-create as part of the implementer agent's flow.
---

# github-pr-review

Performs a real code review against a real PR diff and posts it back to GitHub — this is not a private opinion, it's a `gh pr review` call that shows up on the PR.

## Steps

1. **Fetch the diff**: `gh pr diff <pr-number>`.
2. **Review it** for:
   - Correctness bugs: wrong logic, unhandled edge cases, off-by-ones, broken error handling.
   - Simplification: unnecessary abstraction, dead code, duplicated logic.
   - Only flag things actually visible in the diff — do not speculate about code outside it.
3. **Classify the outcome**:
   - No issues found → `APPROVE`.
   - Issues found that should block merge → `REQUEST_CHANGES`, with each finding as an inline comment (`gh pr review <pr-number> --request-changes --body "<summary>"`, plus `gh api` inline comments if line-level precision is needed).
   - Minor/non-blocking notes → `COMMENT`.
4. **Post it**:
   ```
   gh pr review <pr-number> --approve --body "<summary>"
   # or
   gh pr review <pr-number> --request-changes --body "<summary>"
   ```
5. **Report back** what was actually posted (approve/request-changes/comment) and a link to the PR.

## Guardrails

- Never claim a review was posted without the `gh` call actually succeeding — check its exit status.
- Don't rubber-stamp: only approve if you actually looked at the diff and found nothing worth flagging.
- Keep findings concrete — file, line, what's wrong, why it's wrong. No vague "consider improving X."
- **Self-authored PRs**: GitHub rejects `--approve`/`--request-changes` when the reviewing account is also the PR author ("Can not approve your own pull request"). If `gh pr review --approve` fails with that error, fall back to `--comment` with the same verdict spelled out in the body (e.g. "No blocking issues found — would approve") and note in the report that this ran as the PR author.
