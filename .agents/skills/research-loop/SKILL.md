---
name: research-loop
description: Autonomously advance the EDS research mission through bounded research, independent review, and integration.
---

Follow AGENTS.md. The repository is the source of truth.

Repeat within the assigned time and resource budget:

1. Inspect open issues, PRs and recent findings.
2. Review outstanding PRs and merge eligible contributions.
3. Synchronize with main.
4. Select and claim the highest-value unblocked task. Avoid duplicate work.
5. Execute the research.
6. Verify sources, challenge findings and run relevant tests.
7. Persist results, limitations and negative findings; update relevant issues.
8. Submit a focused PR for independent review.
9. Integrate reviewed contributions and reassess priorities.

Merge only when the current PR head complies with AGENTS.md, relevant tests and independent review have passed, material review findings are resolved, and no conflicts remain.
For independent review, use another agent, a reviewer subagent or an independent automated reviewer that checks the scientific evidence and relevant changes. The author may merge after such review; self-review alone is insufficient.
Exploratory findings may be merged without human review when clearly labeled and independently checked.
Leave changes to the mission or fundamental guardrails for human approval. Follow AGENTS.md for scientific and clinical review requirements.

If independent review is unavailable, leave the PR open and select another unblocked task.
Prefer scientific progress over infrastructure. Avoid force-pushes, bypassing checks and unapproved costs.
Stop when the budget is exhausted or no valuable unblocked work remains.
