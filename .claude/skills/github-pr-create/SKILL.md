---
name: github-pr-create
description: Push a branch with committed changes and open a GitHub pull request for it with gh, with a structured description linking back to the originating issue. Use once code for an issue is committed on a feature branch and ready for review.
---

# github-pr-create

Opens a pull request for a branch that already has committed, working changes. This skill does not write code — it packages already-committed work into a reviewable PR.

## Preconditions

- The changes are committed on a branch other than the repo's default branch.
- The branch builds/tests pass locally (run the project's test command first if one exists; do not open a PR on top of a known-broken build).

## Steps

1. **Push the branch**: `git push -u origin <branch>`.
2. **Determine the base branch** (usually the repo's default branch — check with `gh repo view --json defaultBranchRef`).
3. **Write the PR body**:
   - `## Summary` — 1-3 bullets on what changed and why.
   - `## Related issue` — `Closes #<issue-number>` if this PR resolves a tracked issue (this auto-closes the issue on merge).
   - `## Test plan` — how this was verified (tests run, manual check performed).
4. **Create it**:
   ```
   gh pr create --title "<title>" --body "<body>" --base <default-branch> --head <branch>
   ```
5. **Report back** the PR number and URL from `gh`'s output.

## Guardrails

- Never use `Closes #N` unless the PR actually addresses that issue's acceptance criteria.
- Never report a PR as created without the real URL `gh` returned.
- If there's nothing to diff against the base branch, stop and say so instead of creating an empty PR.
