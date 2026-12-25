---
name: harnessia-develop-high
description: "Deep development, architecture, migration or audit with risk and release evidence."
disable-model-invocation: true
argument-hint: "[task, target, constraints]"
---

# Deep development

**Mandatory credential protection, before any action and throughout the task:**

- Never request secrets in chat or expose them in commands, tool output, replies, logs, code, tests, docs, artifacts or Git. Redact at the source with `<REDACTED>` before displaying, saving or sharing output.
- Access `.env` files, keys, certificates or credential stores only when necessary and explicitly authorized. Use a secret manager or securely injected environment variables. Never hardcode credentials. Use fictitious data in examples, never private project details.
- Check staged changes before committing and all outgoing commits and artifacts before pushing or publishing. Block delivery if secrets are suspected. Report only the location and type, never the value. Recommend revocation or rotation if exposed.

Only run on explicit user invocation, for this task. Resolve [the lifecycle](../../references/lifecycle.md) from the real directory of this SKILL.md after following symlinks, never from the working directory. Read it and follow its topic links only as needed. Include relevant indirect consumers and failure paths within scope. A review, design or plan stays read-only.

Trace duplicated rules, complexity hotspots and version-specific paths to their owners and consumers. For cross-module changes, apply `architecture.md` beside the lifecycle reference. Distinguish shared policy from similar code that must evolve independently.

For each material requirement, connect the expected outcome to its contract, implementation or proposal, verification and remaining uncertainty. Compare viable designs when trade-offs affect the decision. Trace sensitive inputs, state transitions and recovery. Check relevant compatibility, migrations, concurrency, permissions, accessibility, performance and operational impact. For a general quality audit, cover all applicable sections of `quality.md` beside the lifecycle reference. Apply both passes in `review.md` to the final integrated change. A self-review is not an independent review.

Report decisions and blockers first, then evidence by risk, uncovered cases and any rollout, monitoring or rollback requirements. Distinguish proposed, implemented and verified behavior. Summarize repetitive evidence once. Do not create a report file, dispatch agents or execute a release just because this mode is deep.
