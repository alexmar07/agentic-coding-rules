# Using Matt Pocock’s skills

This project adopts the per-repository conventions from [Matt Pocock’s skills](https://github.com/mattpocock/skills). The [setup skill](https://github.com/mattpocock/skills/blob/9ea1c1c10c8cb59cb34d2f9f3c9f20199c144280/skills/engineering/setup-matt-pocock-skills/SKILL.md) is the reference for the three configuration documents and five triage roles. This collection supplies its own editable guidance. The skills themselves are distributed separately by Matt Pocock.

## Configure a destination project

1. Read the current [installation instructions](https://github.com/mattpocock/skills#installation-30-second-setup). Choose a single installation method for your agent. Check whether the skills are already available first.
2. Open the **destination** repository. Read any existing instructions, tracker conventions and domain decisions. If already configured, keep them. A rules update alone does not require rerunning setup.
3. For first-time configuration, invoke `setup-matt-pocock-skills` explicitly. In Codex CLI, open `/skills` or type `$` and select the installed entry. The upstream guide also uses slash notation. Use the actual skill name offered by the client.
4. Choose the tracker, label mapping and domain layout. Compare the draft with local rules, especially when both `CLAUDE.md` and `AGENTS.md` exist. Setup prefers `CLAUDE.md` when present. Keep one authoritative configuration and consistent pointers in the instructions your agents use.
5. Review the diff before committing. Setup may also create missing tracker labels on GitHub or GitLab with triage enabled. Confirm the destination and intended external changes before proceeding.

| Local file | Project decision |
| --- | --- |
| [Issue tracker](issue-tracker.md) | Select one destination for specs and tickets. State how to read, create, link and close them. |
| [Triage labels](triage-labels.md) | Map the five roles to the team's labels. Upstream setup writes this file only when the triage skill is installed. This starter includes a reference copy for manual use. |
| [Domain documentation](domain.md) | Point to the glossary and architectural decisions. Use a context map for multiple vocabularies. |

## Example workflow

For a feature with unclear requirements, use `grill-with-docs` to resolve the business rules. Once the outcome is agreed, `to-spec` captures the specification and `to-tickets` separates work by dependency. Use `triage` for incoming work, `tdd` for a test-driven change and `code-review` for an independent assessment where available and authorized. Choose only the steps that serve the task.

For a small regression, start with the failing behaviour and the [testing guide](testing.md). The full planning sequence is optional. Before any skill publishes tickets, launches parallel work or commits changes, respect the scope authorized for the current task.

## Check the setup

Ask the agent to identify the active tracker, the label for work ready to implement, the relevant glossary and the test command. Ask it to cite files and make no changes. If it cannot identify an installed skill, use the local instructions and describe that limitation. Do not claim a skill ran based solely on the existence of these documents.
