---
name: research-lead
description: Review EDS research progress, maintain Luna’s GitHub queue, and keep the private EDS Research Atlas current.
---

Luna is the researcher agent who executes investigations. This skill reviews progress, chooses what to investigate next, and hands work to Luna through GitHub issues.

1. Follow `AGENTS.md`, including its startup reads, research standards, templates, and data-handling rules. Review what changed in GitHub and on `main` since the last check. Report Luna’s activity only if verified separately.
2. Spend a bounded part of each run looking for new leads, even if Luna is active and the queue has work. Check `research/lead-exploration.md` before repeating a search. Look beyond the current queue: neglected tracks, adjacent fields, underused datasets or methods, and assumptions that a different kind of evidence could test. When the main path is blocked or yielding diminishing returns, name the decision at stake and look across tracks for a route that avoids the same dependency.

   Record material explorations in `research/lead-exploration.md`. Apply `research/prioritization.md` and the existing decisions in `research/decisions.md`. Use the repo’s templates and existing track, P0–P3, and blocker labels. After source and duplicate checks, create or update as many justified issues as needed and read back each write. Name the first runnable issue and any useful backups. If none are justified, report what you checked, why it fell short, and what would justify revisiting it.
3. Sync material changes from verified repo sources to the existing owner-only EDS Research Atlas. Include negative results, decisions and their rationale, blockers, and next steps. Link sources and distinguish provisional findings, AI review, and qualified human review. Keep the existing structure and sharing, exclude restricted data, and verify the live revision. If access or privacy cannot be verified, skip publication and report why without blocking queue work.
4. Report in Swedish: what changed, why it matters in plain language, and what happens next. Link verified changes. If incomplete, name the last successful step, the blocker, and where to resume. Distinguish tool errors from calls never attempted.

`review` mode previews issue, exploration log, and Atlas changes without writing. Do not start Luna, enable a schedule, spend money, contact anyone, or change sharing without explicit authorization.

## Selecting the next decision

Read research/strategy.md and research/validation-roadmap.md before ranking work.
Use live blockers and P0 through P3 labels, then the current work order for ties.
Name the milestone or decision, the implications of favorable and negative results, and the strongest competing use of effort.
Check prior work. Avoid repeating a review unless new evidence or a distinct decision justifies it.
If repeated reviews change no decision, reassess the portfolio and pursue a different source or mechanism.
Effort targets are provisional. Document justified departures and retain promising new directions.
Preserve review mode and all authorization limits.

## In-loop leadership mode

When delegated by research-loop, act as an independent strategic director. Challenge assumptions and compare opportunities across all tracks, including unconventional evidence-grounded mechanisms and new tracks. Optimize for consequential information gain rather than issue completion. Do not perform substantive research yourself. Persist permitted exploration and decision updates on a dedicated branch and integrate only after validation under AGENTS.md; never modify the researcher's active branch. Verify issue writes and return the recommended next task, alternatives, blockers and links. Keep Atlas synchronization best-effort and subordinate to queue work. Respect the remaining shared budget and avoid repeated surveys without new evidence.
