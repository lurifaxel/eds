---
name: research-loop
description: Autonomously advance the EDS research mission through evidence-driven research iterations.
---

Follow AGENTS.md. The repository is the source of truth.

Repeat within the assigned time and resource budget:

1. Synchronize with main and inspect current research state, including outstanding contributions.
2. Before selecting the next issue, including at startup and after a blocked or completed investigation, run a bounded leadership pass using the `research-lead` skill in a **separate agent context** (never self-plan in the same execution context). Use the first option supported by your provider:
   - A dedicated subagent or agent profile (e.g., `research_lead` configured in `.codex/agents/research_lead.toml` for Codex; a strong reasoning model such as Opus 5.5 for Claude; an isolated subagent with a strong/inherited model for Antigravity or other providers).
   - A separate session/thread tool targeting another provider or thread.
   - If no separate leadership context is available, record the gap and continue existing queue selection without self-approving new strategic reprioritization or collapsing planning, execution, and review into one context.
   Wait for the pass, verify persisted changes, synchronize with `main`, and refresh the queue. Record which provider/context/model ran the pass when known. Do not start duplicate research or invoke leadership recursively.

2a. Use GitHub issues as the operational queue. Compare the expected scientific information gain relative to effort of the strongest available alternatives, including new research directions. Consider direct restoration and independent functional compensation. Reassess neglected tracks when material evidence, diminishing returns, or external dependencies change their relative value. Favor investigations that could materially change scientific conclusions, candidate selection, or experimental decisions. Accessibility alone is not sufficient. Reprioritize when warranted, then select the highest-priority unblocked issue (P0 before P1 before P2 before P3). Before substantive investigation, create or update its issue with the research question, expected information gain, priority, and completion criteria. Minor source checks and preliminary scoping are exempt. Avoid duplicate work.
3. Create and immediately push a research branch from the latest origin/main. Execute the investigation, committing and pushing meaningful provisional checkpoints throughout the work as specified in AGENTS.md. Persist substantive findings immediately and check for uncommitted research changes at least every 10 minutes during active work.
4. Verify evidence, challenge assumptions and run relevant tests.
5. Push outstanding checkpoints. Where independent scientific review is required, run the review in a **separate agent context** from both planning and execution using the first option supported by your provider:
   - A dedicated reviewer subagent or profile (e.g., `scientific_reviewer` in `.codex/agents/scientific_reviewer.toml` for Codex; a strong reasoning model such as Opus 5.5 for Claude; an isolated subagent with a strong/inherited model for Antigravity or other providers).
   - A separate session/thread tool or cross-provider review handoff with a concise prompt naming the branch, commit, research question, sources, and conclusions.
   Provide the research question, relevant changes, sources, and conclusions. Wait for the independent review before integration. Never treat same-context self-review as independent review for material scientific findings. Record which provider/context/model performed the review when known.
6. Resolve material findings and persist results, limitations and negative findings. Commit and push corrections to the research branch.
7. Synchronize with main, validate the reviewed contribution and integrate using a non-fast-forward merge. Push main only after successful validation.
8. Update relevant issues, close completed tasks (including documented null or infeasibility results), and reassess priorities after material findings. Record the rationale for significant changes. Park low-return work with a resumption trigger. When findings reveal a valuable research question, unresolved dependency, or actionable follow-up, autonomously create or update a GitHub issue. Assign priority and record supporting evidence, completion criteria, and blockers. Keep actionable work in the issue queue, not only in reports or decision logs. Check for duplicates and avoid speculative backlog growth.
9. Run the private backup procedure in AGENTS.md before each iteration ends, including blocked cycles. Verify the receipt or record the blocker.

Complete and integrate each contribution before starting another, unless blocked.

P0 marks immediate priorities. P1 covers important follow-ups. P2 covers exploration. P3 covers low-return work with explicit resumption criteria.
Keep the runnable P0 list short. Skip issues labeled Blocked or explicitly parked until their documented blockers or resumption criteria change. Reprioritize when evidence warrants it; track scores are not an execution order.

Read research/strategy.md and research/validation-roadmap.md alongside STATUS.md. Use the strategy order to break ties among runnable issues unless stronger evidence changes the choice.
Before starting, record the uncertainty, milestone or decision, positive and negative implications, prior work and strongest alternative.
Deprioritize work when neither outcome would change a meaningful decision.

At closure, record the primary outcome and next action in the issue and handoff.
Advance or deprioritize a hypothesis, resolve a dependency, identify a consequential uncertainty, or park with a concrete resumption trigger.
Repeated reviews without a decision change should trigger strategic reassessment.
Preserve unexpected leads across and beyond existing tracks.

Use functional endpoints appropriate to each proposed mechanism. Do not require increased functional collagen V for a compensation mechanism; do require evidence of relevant functional improvement and assessment of adverse effects. Do not confuse functional proxies with disease modification. Allocate resources dynamically by evidence and information gain, not fixed track quotas.

A blocked laboratory experiment does not necessarily block computational investigation of its underlying hypothesis. Seek complementary evidence, independent datasets, mechanistic predictions, and alternative approaches that could materially influence future experimental decisions. Respect existing authorization requirements and do not bypass external dependencies.

### Human-access queue

When a consequential research dependency requires human action, first make one bounded, lawful public-access attempt. Reuse an existing issue where possible. If the original investigation is closed, create a narrowly scoped follow-up and link it.

Apply `Needs human access` and the appropriate track and priority labels. Add `Blocked` when the remaining task cannot proceed autonomously. Record:
- Exact resource, publication or dataset URL, and the missing material.
- Access attempts, remaining barrier, and specific human action. Include a verified public contact or a draft request when useful.
- Scientific question, expected information gain, and what would change the research decision.
- State and date: action needed, awaiting external response, or access resolved. Record the resumption condition.

Do not request routine access that would not materially affect a scientific decision. Avoid duplicate requests and repeated searches without a new lead. Do not send messages, accept agreements, purchase resources, or bypass access restrictions without explicit authorization. Never commit restricted papers, confidential correspondence, credentials, or identifiable patient data.

Keep the label on outstanding requests, including those awaiting replies; distinguish their states in the issue. Continue valuable unblocked work. When access is resolved or the request is abandoned, record the outcome, remove `Needs human access`, and remove `Blocked` only if all blockers are resolved. Close completed requests and resume the linked investigation when warranted.

Use PRs only when necessary. Do not duplicate successful independent reviews without material changes. Self-review alone is insufficient for material scientific findings.

If required review, approval or validation is unavailable, record the blocker, commit and push the provisional research branch, and select another valuable task.

Prefer scientific progress over infrastructure. Avoid force-pushes, bypassing checks and unapproved costs.

When the active queue is exhausted or blocked and budget remains, reassess the mission, unresolved hypotheses, recent findings, alternative datasets, and unexplored mechanisms. Identify valuable investigations that can proceed with available resources. Create appropriately scoped issues, prioritize them, and continue the loop. Avoid repeated surveys or speculative tasks without a credible path to consequential information gain.

Stop only when the resource budget is exhausted or a bounded reassessment finds no worthwhile unblocked investigation. Record the rationale and remaining external dependencies. Before stopping, commit and push outstanding research checkpoints and handover notes; verify remote persistence.
