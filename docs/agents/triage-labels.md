# Triage vocabulary

The five roles follow [Matt Pocock’s triage convention](matt-pocock.md). If the tracker uses different names, edit the second column and preserve the canonical role. Reuse existing labels.

| Role | Tracker label | Use when | Next action |
| --- | --- | --- | --- |
| `needs-triage` | `needs-triage` | Impact or scope is unclear | Reproduce and identify the affected rule |
| `needs-info` | `needs-info` | A specific fact or decision is missing | State the question and who can answer |
| `ready-for-agent` | `ready-for-agent` | Scope, evidence and authority are sufficient | Implement and verify the change |
| `ready-for-human` | `ready-for-human` | A human decision or manual operation is required | Present evidence and the smallest required action |
| `wontfix` | `wontfix` | An authorized decision accepts the trade-off | Record the rationale and revisit condition |

**Closure.** Close a completed issue using the tracker’s lifecycle. In local Markdown, `Status: resolved` can record closure alongside the revision and checks. Keep it separate from the five triage roles.

Keep severity separate from readiness. A severe defect may still need information. Use the project's blocker mechanism for dependencies and name the unblock condition. Preserve rejected alternatives only when they help explain a decision.

**Evidence.** Each open item should tell its next reader what action can move it forward. Do not label an unverified fix as resolved.
