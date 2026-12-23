# Agentic Coding Rules

**English** · [Italiano](README.it.md)

Use [AGENTS.md](AGENTS.md) to tell a coding agent how to make changes and verify the results. It links to 18 guides that explain when to apply a rule, what can go wrong and how to test the outcome.

## Use the rules in another project

Each project keeps its own copy of the rules. Use a single clone of this repository to adopt the rules and check for updates. The examples below assume that `agentic-coding-rules` and `my-project` share a parent directory. Run the commands from that directory and replace `my-project` with your project’s directory name.

### First use

Skip the first command if you already have a clone. If the destination directory does not exist yet, create it with `mkdir my-project`.

```bash
git clone https://github.com/alexmar07/agentic-coding-rules.git
python3 agentic-coding-rules/scripts/adopt.py my-project
```

The second command previews the changes. Add `--apply` to create the missing files.

```bash
python3 agentic-coding-rules/scripts/adopt.py my-project --apply
```

The [adoption script](scripts/adopt.py) requires Python 3.10 or later. It copies only `AGENTS.md`, `docs/agents/` and `docs/templates/`. It leaves existing files, including your README, Git history and dependencies untouched. It does not install skills or create commits.

| Result | Meaning |
| --- | --- |
| `WOULD ADD` | The preview identified a missing file. |
| `ADDED` | The script created the file. |
| `KEEP` | The local file already matches the source. |
| `REVIEW` | The local file differs. The script left it untouched. Compare the versions and merge the parts you need. |

### Existing projects

Run the same commands. If `AGENTS.md` appears under `REVIEW`, integrate the relevant rules and links into your existing file. Keep your local commands and approved decisions. Here’s a prompt you can use with your agent.

> Compare our AGENTS.md with the one in ../agentic-coding-rules. Add missing rules and links to the relevant guides. Preserve our architecture, commands, tracker, labels and domain documentation. Keep a single Agent skills section. Show me the diff and flag any conflicts before committing.

Use the [project profile](docs/templates/project-profile.md) to record your stack, verification commands and local constraints. Review the diff and check for new files with `git status --short` before committing. If you adopt only some guides, keep their dependencies and update the links.

### Updates

From the common parent directory, run `git -C agentic-coding-rules pull --ff-only`. Preview the changes again and compare the files marked `REVIEW`. Each project keeps its own copy. Even with `--apply`, you merge changes to existing files manually.

## Matt Pocock’s skills

The conventions for issue tracking, triage and domain documentation follow [Matt Pocock’s skills](https://github.com/mattpocock/skills). The [original setup skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) configures those conventions for each project. You can also use the guides in this collection independently.

| Local document | Project decision |
| --- | --- |
| [issue-tracker.md](docs/agents/issue-tracker.md) | Where to keep specifications and tickets, such as GitHub Issues or files under `.scratch/` |
| [triage-labels.md](docs/agents/triage-labels.md) | How the five triage roles map to the labels your team uses |
| [domain.md](docs/agents/domain.md) | Where to find the glossary and architecture decisions |

See the [skills guide](docs/agents/matt-pocock.md) for an example workflow from specification to review.

## Choose the right guides

| When changing… | Start with… | What to verify |
| --- | --- | --- |
| A live list | [Frontend](docs/agents/frontend.md) | A late response cannot restore an older state. |
| A queue or pipeline | [Concurrency](docs/agents/concurrency.md) and [pipelines](docs/agents/pipelines.md) | A stale worker cannot overwrite newer progress, and waiting stages resume when their dependencies are ready. |
| A calculation or transfer | [Money](docs/agents/financial-correctness.md) and [dates](docs/agents/temporal-consistency.md) | Line items, totals and exports agree for the same scope. |
| An agent that proposes actions | [Governance](docs/agents/ai-governance.md) and [evaluation](docs/agents/experiments.md) | A well-formed proposal can still fail if it names the wrong target. |
| Several modules | [Events](docs/agents/domain-events.md) and [review](docs/agents/review.md) | After an interruption, the result matches a full recomputation. |

See [AGENTS.md](AGENTS.md) for the full index. Templates cover the [project profile](docs/templates/project-profile.md), [issue](docs/templates/issue.md), [architecture decision](docs/templates/adr.md) and [review](docs/templates/review.md).

## Example request

> Fix the bug where a completed row returns to “in progress” after a page change. Reproduce the sequence with controlled responses, confirm the test fails before the fix and check the polling behaviour. Report what you ran and what remains unverified.

## Verify this repository

Run both checks from the repository root with Python 3.10 or later. They use only the standard library.

```bash
python3 scripts/check_docs.py
python3 scripts/test_adopt.py
```

The first checks the guide index, inline local Markdown links and code fences. The second uses temporary directories to test previews, repeated adoption and preservation of local files.

Use the destination project’s own tests and CI to verify changes to its code.
