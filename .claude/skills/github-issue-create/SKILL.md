---
name: github-issue-create
description: Turn a piece of refined intent (a bug report, a feature idea, a task) into a well-structured GitHub issue and create it with the gh CLI. Use whenever the user has described something they want tracked but it doesn't exist as a GitHub issue yet.
---

# github-issue-create

Creates a single, well-formed GitHub issue from a description of intent. This skill assumes the intent has already been clarified (ambiguous requests should be refined with the user *before* this skill runs — see the `issue-drafter` agent, which does exactly that and then calls this skill).

## When to use

- The user describes a bug, feature, or task and wants it tracked on GitHub.
- Do NOT use this for vague, one-line requests ("add search") — ask clarifying questions first so the issue is actionable without further back-and-forth.

## Steps

1. **Confirm the target repo.** Use the current repo (`gh repo view`) unless the user names another one explicitly.
2. **Draft the issue** with this structure:
   - **Title**: imperative, specific, under ~70 chars (e.g. "Add pagination to /api/publications endpoint", not "Pagination").
   - **Body**:
     - `## Context` — why this matters / what triggered it (1-3 sentences).
     - `## Acceptance criteria` — a checklist (`- [ ]`) of concrete, testable conditions.
     - `## Notes` — technical pointers (relevant files, related issues/PRs) if known. Omit this section if there's nothing concrete to add — don't pad it.
3. **Pick labels** from the repo's existing label set (`gh label list`) that fit — e.g. `bug`, `enhancement`. Don't invent new labels without asking.
4. **Create it**:
   ```
   gh issue create --title "<title>" --body "<body>" --label "<label1>,<label2>"
   ```
5. **Report back** the issue number and URL returned by `gh`. Never claim an issue was created without the URL to prove it.

## Guardrails

- Never fabricate an issue number or URL — only report what `gh` actually returned.
- If `gh issue create` fails (auth, repo permissions, etc.), surface the real error instead of pretending it worked.
- One issue per distinct piece of work. Don't bundle unrelated asks into a single issue.
