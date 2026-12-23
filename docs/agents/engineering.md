# Engineering decisions

Use this guide when a change affects boundaries, introduces a dependency or makes one component responsible for new behaviour.

## Trace the change

Identify the caller, the rule owner, the state that changes and downstream readers. Verify the public interface, implementation, registration and tests. A roadmap entry alone gives no evidence that a module exists. Compare the requested design with a smaller option against the same criteria, including failure recovery and future maintenance.

## Keep responsibilities clear

- Let entrypoints translate transport data. Coordinate transactions and side effects in use cases. Keep calculations testable with explicit time, randomness and data. Adapt these roles to the existing architecture.
- Call another module through its public interface. Give shared types one owner. Map different meanings explicitly at boundaries. Check generated clients when a contract changes.
- Prefer a concrete implementation until substitution, independent testing or genuinely different implementations justify a port. Record the added cost, owner and removal path of a new dependency.
- Validate external values once at the edge. Preserve useful typed errors through the application. Catch broadly only at a boundary that records the failure and makes a deliberate recovery decision.
- Use comments to explain a constraint or trade-off that the code cannot express directly. Keep issue history in version control.

## Recognize excessive complexity

A service with optional dependencies for unrelated features, a UI component that decides policy or a change repeated across several modules deserves a design review. Around 800 lines, inspect responsibilities even if the file still reads well. A long declarative catalog can remain together. Split independent rules behind the same public interface when this reduces what a maintainer must understand.

**Evidence.** Show one call path before and after the change. Explain which decision now has a single owner and verify existing clients. For a lasting trade-off, use the [decision record](../templates/adr.md).
