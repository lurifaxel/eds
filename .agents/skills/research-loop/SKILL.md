---
name: research-loop
description: Autonomously advance the EDS research mission through evidence-driven research iterations.
---

Follow AGENTS.md. The repository is the source of truth.

Repeat within the assigned time and resource budget:

1. Synchronize with main and inspect current research state, including outstanding contributions.
2. Select the highest-value unblocked task. Avoid duplicate work.
3. Create a research branch and execute the investigation.
4. Verify evidence, challenge assumptions and run relevant tests.
5. Spawn the `scientific_reviewer` subagent where independent scientific review is required. Provide the research question, relevant changes, sources and conclusions. Wait for its review before integration.
6. Resolve material findings and persist results, limitations and negative findings.
7. Synchronize with main, validate the integrated changes and merge using a non-fast-forward merge. Push only after successful validation.
8. Update relevant issues and reassess priorities.

Complete and integrate each contribution before starting another, unless blocked.

Use PRs only when necessary. Do not duplicate successful independent reviews without material changes. Self-review alone is insufficient for material scientific findings.

If required review, approval or validation is unavailable, record the blocker, preserve the branch and select another valuable task.

Prefer scientific progress over infrastructure. Avoid force-pushes, bypassing checks and unapproved costs.

Stop when the budget is exhausted or no valuable unblocked work remains.
