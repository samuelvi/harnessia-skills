---
name: harnessia-develop-mid
description: "Develop a feature, fix or review across a module and its direct consumers."
disable-model-invocation: true
argument-hint: "[task, target, constraints]"
---

# Standard development

Only run on explicit user invocation, for this task. Resolve [the lifecycle](../../references/lifecycle.md) from the real directory of this SKILL.md after following symlinks, never from the working directory. Read it and follow its topic links only as needed. Apply the requested stages to one end-to-end behavior, its owning module and direct consumers. Do not start a project-wide audit.

Trace a representative input and a significant failure through the module. Identify the owner of the rule, equivalent paths and any shared defaults. Check each direct consumer affected by a change. Choose the smallest compatible design. Validate observable behavior and changed interfaces. Check the request and technical quality separately. Reviews and plans are read-only.

Report the outcome, key decision, verification and outstanding risks concisely. Cite affected files or contracts; include reproduction evidence for defects. Skip routine logs and empty sections. Do not escalate to another mode.
