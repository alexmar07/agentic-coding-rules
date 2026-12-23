# Project profile

Replace these prompts with verified local facts. Put relevant sections in the root instructions or link this profile from them.

## Purpose and scope

- Users and primary outcome
- Current capabilities and planned work
- Business invariants and their owners
- Source of truth for requirements, decisions and conflicts

## Working environment

| Operation | Exact command and working directory | Prerequisites and side effects |
| --- | --- | --- |
| Install from lockfile | | |
| Start isolated services | | |
| Run a focused test | | |
| Run mandatory checks | | |
| Regenerate contracts | | |
| Build and exercise critical flows | | |

## Boundaries

- Public APIs, dependency direction and composition roots
- Data scopes, test fixtures and prohibited data
- Generated files and migration compatibility
- Dependency, release and publication permissions
- Applicable guides, local exceptions and review conditions

## Worked example

For an order service, the invariant might be one receipt per accepted payment. The payment handler owns the rule. A replay after a timeout must return the existing receipt. The proof is a transaction test with a repeated payment ID and an assertion on the stored receipt count.
