# Development lifecycle

Use the host's instructions, project vocabulary and requested language. Each stage can be requested independently. The selected mode controls depth and output, never authority. A shorter answer changes reporting, not required checks. Stay in the current session and mode unless the user explicitly requests otherwise.

## 1. Define the outcome

- Identify the project, user need, current behavior, target behavior, constraints, non-goals and evidence of success. Use existing acceptance criteria or the user's request. Separate verified facts, reversible assumptions and decisions that need the user. For a new project establish the smallest useful vertical slice and supported environments.
- Read-only for analysis, a plan, review or audit. Present plans in chat unless a file is requested. Written plans and drafts follow the [temporary-file rules](testing.md#comprobaciones-efímeras). Implement when requested. A bare invocation reviews the local project diff without editing; if there is no clear target, ask. Ask only about choices that materially affect the result.
- Honor combined filters throughout, including generated files, formatters and fixes. Production-only excludes tests, fixtures, helpers, docs and configuration from edits; run existing tests. Documentation-only permits docs, skills and examples. Limit language-specific edits to that language. Report work blocked by filters.

## 2. Establish the baseline

Identify the actual target checkout from the request and host bindings. Never assume the skills directory is the project. Read relevant instructions, manifests, versions, nearby implementations and tests. When applicable, check `git status --short --branch` in the owning checkout. Preserve existing edits. Establish the smallest relevant baseline before changes; use read-only inspection for reviews.

### Choose references

Resolve links from this file. Select by behavior and risk, not just file extension. Read only the required sections, once. For mixed projects use the relevant manifest, build target and CI job for each changed component.

- Design, implementation or code review: [development principles](quality.md#principios-de-desarrollo) and the [matching language](quality.md#estándares-por-lenguaje). Local contracts take priority.
- Domain modeling, ports and adapters, CQRS, events, UI, diagrams, external skills or multiple agents: select the relevant row from [routing](skill-routing.md). Do not invoke another workflow automatically.
- Shared defaults, boundaries, migrations, storage or external effects: [architecture](architecture.md).
- Refactoring or suspected duplication and complexity: [code smells](code-smells.md). For maintenance, select the relevant [quality tasks](quality.md#alcance).
- Bug, failing check or intermittent behavior: [debugging](debugging.md).
- Changed behavior, coverage decisions or test edits: [testing](testing.md), even when no test file appears in the diff.
- Review, audit or nontrivial final diff: [review](review.md). Public contract or configuration changes also require checking affected [documentation](quality.md#6-revisar-la-documentación-las-skills-y-los-ejemplos).

Prefer targeted search and short excerpts. Reserve context for verification. If interrupted, summarize the objective, decisions, changed paths, verified state, blockers and next action in chat. Recheck mutable facts on resumption. Never install tools or load an entire catalog to satisfy a reference.

## 3. Design and implement

Map the path from input to visible outcome, including ownership, errors and persistent effects. Define invariants and testable acceptance criteria. Before creating a parallel implementation, identify the nearest equivalent and the gap preventing reuse. For breaking changes identify consumers and a compatibility or migration path before editing.

For authorized implementation, work in small verifiable increments. Reproduce defects first. Keep behavior changes distinct from structural cleanup. Validate untrusted input, enforce authorization at the operation, protect secrets and preserve recoverable state. For UI work cover loading, empty, error, keyboard and accessibility states when applicable. Update contracts, documentation and examples within scope.

## 4. Verify

Map each material criterion to observable evidence or a gap. Distinguish `pass` (verified), `needs_changes` (observed defect), `blocked` (missing prerequisite) and `not_run` (not executed). A configured tool, fixture or test file proves no execution. Reuse evidence only while relevant code, configuration, inputs and runtime are unchanged. Recheck affected behavior after integration.

Start with targeted behavioral checks. Expand to integration, build, static analysis, security, performance or end-to-end checks according to impact and mandatory project rules. Compare against the baseline. Check the final diff against the request first and engineering quality second. Never count an incomplete review as a pass.

## 5. Delivery and operation

Report what changed or what was found, how it was verified and what remains. For findings include location, trigger, impact and action. Separate blockers from suggestions. Prefer short evidence over raw tool output. Keep only necessary project documentation and specifications in `docs/`. Check that no smoke tests, temporary scripts, plans or outputs entered the permanent suite, documentation or Git index. Clean up task-owned temporary files when no longer needed.

When delivery is in scope, identify prerequisites, rollout order, observable success, failure thresholds and rollback or recovery. Account for irreversible migrations. After an authorized rollout, check the deployed version, critical behavior and health signals. If verification fails, report the state and follow the authorized recovery plan. Do not commit, push, publish, deploy, migrate live data or delegate without authorization for that action.
