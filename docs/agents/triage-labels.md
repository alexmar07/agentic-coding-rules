# Triage vocabulary

Use the existing project labels first. These defaults describe the next action when the project has no defined workflow.

| State | Use when | Next action |
| --- | --- | --- |
| `needs-triage` | Impact or scope is unclear | Reproduce and identify the affected rule |
| `needs-info` | A specific fact or decision is missing | State the question and who can answer |
| `ready-for-agent` | Scope, evidence and authority are sufficient | Implement and verify the change |
| `ready-for-human` | A human decision or manual operation is required | Present evidence and the smallest required action |
| `wontfix` | An authorized decision accepts the trade-off | Record the rationale and revisit condition |
| `resolved` | Acceptance criteria have supporting evidence | Link the revision and checks |

Keep severity separate from readiness. A severe defect may still need information. Use the project's blocker mechanism for dependencies and name the unblock condition. Preserve rejected alternatives only when they help explain a decision.

**Evidence.** Each open item should tell its next reader what action can move it forward. Do not label an unverified fix as resolved.
