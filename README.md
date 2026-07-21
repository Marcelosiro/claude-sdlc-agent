# claude-sdlc-agent

Claude Code skills and agents that harness Claude for the software development
lifecycle: turning rough intent into a well-defined GitHub issue, implementing
that issue end-to-end, opening the pull request, and running an automated
code review against it.

## What's in here

**Skills** (`.claude/skills/`) — reusable building blocks, each a thin wrapper
around the `gh` CLI:

- `github-issue-create` — drafts and files a GitHub issue (title, context,
  acceptance criteria, labels) from already-clarified intent.
- `github-pr-create` — pushes a branch and opens a pull request with a
  structured description linking back to the originating issue.
- `github-pr-review` — fetches a PR's diff, reviews it for correctness and
  simplification issues, and posts the review back to GitHub.

**Agents** (`.claude/agents/`) — compose the skills above into a workflow:

- `issue-drafter` — talks to a developer, asks clarifying questions if the
  request is ambiguous, and files the issue via `github-issue-create`.
- `issue-implementer` — takes an existing issue, writes the code, opens the
  PR via `github-pr-create`, then reviews it via `github-pr-review`.

```mermaid
flowchart LR
    A[Developer's rough idea] --> B[issue-drafter]
    B -->|github-issue-create| C[GitHub Issue]
    C --> D[issue-implementer]
    D -->|implements code| D
    D -->|github-pr-create| E[Pull Request]
    D -->|github-pr-review| F[Review posted on PR]
```

## Prerequisites

- [Claude Code](https://claude.com/claude-code) installed.
- [`gh` CLI](https://cli.github.com/) installed and authenticated
  (`gh auth status`) with `repo` scope.
- A git repository with a GitHub remote to run the agents against.

## Usage

From inside a repo where you want issues/PRs created:

```
# Turn an idea into an issue
"Use issue-drafter: we should paginate the /publications endpoint,
 it currently returns everything in one response."

# Implement an existing issue end-to-end
"Use issue-implementer on issue #17."
```

Every action these agents report (issue filed, PR opened, review posted) maps
to a real `gh`/`git` command that ran in that session — check the linked
issue/PR URLs to see it firsthand.
