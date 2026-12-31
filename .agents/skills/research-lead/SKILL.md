---
name: research-lead
description: Review EDS research progress, maintain Luna’s GitHub queue, and keep the private EDS Research Atlas current.
---

Luna is the researcher agent who executes investigations. This skill reviews progress, chooses what to investigate next, and hands work to Luna through GitHub issues.

1. Follow `AGENTS.md`, including its startup reads, research standards, templates, and data-handling rules. Review what changed in GitHub and on `main` since the last check. Report Luna’s activity only if verified separately.
2. Spend a bounded part of each run looking for new leads, even if Luna is active and the queue has work. Check `research/lead-exploration.md` before repeating a search. Look beyond the current queue: neglected tracks, adjacent fields, underused datasets or methods, and assumptions that a different kind of evidence could test. When the main path is blocked or yielding diminishing returns, name the decision at stake and look across tracks for a route that avoids the same dependency.

   Record material explorations in `research/lead-exploration.md`. Apply `research/prioritization.md` and the existing decisions in `research/decisions.md`. Use the repo’s templates and existing track, P0–P3, and blocker labels. After source and duplicate checks, create or update as many justified issues as needed and read back each write. Log the reason for every dropped issue and every source checked and rejected, in `research/lead-exploration.md`. Name the first runnable issue and any useful backups. If none are justified, report what you checked, why it fell short, and what would justify revisiting it.
3. Run the [private Atlas check](#private-atlas-check) every time, including delegated leadership passes and runs without new issues.
4. Apply the role-separation handoff below before reporting. Report in Swedish what changed, why it matters, and what happens next. Link verified changes. If incomplete, name the last successful step, blocker and resumption point. Distinguish tool errors from calls never attempted.

## Private Atlas check

The owner authorizes ongoing updates to the existing owner-only EDS Research Atlas under #150.
This permission covers private Site updates only. Never change sharing, create a replacement Site or publish restricted material.
In review mode, report the proposed changes without writing.

1. Identify the publish target: the existing owner-only EDS Research Atlas under #150, and nothing else. Locate it with the publish tool your agent has, and read its access policy and latest successful deployment.
   Claude: the claude-artifacts `publish_version` tool, once `get_artifact` confirms the Atlas slug and owner-only access. Codex: no publish tool is verified in this repository; if none is available, the publish is pending.
   Require one owner and no other users, groups, editors or external visitors. Stop publication on any ambiguity.
2. Compare the deployed source with current main, reviewed local outcomes, the decision log and the full GitHub issue queue.
   Include changed conclusions, negative results, blockers, priorities and next actions even if no issue changed state.
   Keep GitHub status distinct from a local review. Use only permitted aggregate summaries with traceable sources.
   Exclude correspondence, private workbooks, unpublished third-party data, personal information, credentials and sample values.
3. For material changes, refresh the briefing, searchable map, related decisions, dates, counts and sources. Preserve previous briefings, Academy and existing structure.
   Distinguish provisional findings, AI review and qualified human review. Check coverage, links, rendering and privacy before saving.
   Build the site with `python3 scripts/build_static_atlas.py`, which writes `site/dist/index.html` without AI involvement. Then publish `site/dist/index.html` to the Atlas target from step 1. Recheck for newer versions before writing and reconcile concurrent changes.
4. Verify successful deployment, saved version, live URL and unchanged owner-only access. Report the verified version and what changed.
   If current, report the checked version without creating a duplicate. Never equate a repository build with a live update.
   If no publish tool is available, report the build as done and the publish as pending.
   If blocked, record the missing capability and pending changes. Retry at the next pass and continue research.
   When a delegated context lacks Sites access, return the pending check to the owning thread before reporting completion.

## Role separation and handoff

The same agent context must not perform planning (`research-lead`), execution (`research-loop`), and independent review (`scientific_reviewer`). Keep each role in a separate agent context, thread, subagent, or session.

The owner explicitly requests starting the researcher after every standalone research-lead run, unless the current request says to pause or preview only.
In `review` mode, preview changes without writing or starting the researcher. In delegated research-loop mode, return the handoff to the running researcher. Never start a second loop.

After updating the queue, hand off to the researcher using the first available option supported by your provider:

1. **Existing session/thread tool** (e.g., Codex thread tools locating the existing **EDS research** thread, or an equivalent session-messaging tool in another provider). Verify its identity and current activity.
   - If idle, send one message asking the researcher to synchronize with `main` and run `research-loop` under `AGENTS.md`. Include the first runnable issue, decision criteria, alternatives, and blockers.
   - If no issue is runnable, ask the researcher to check for changed prerequisites once and report any remaining blockers. Preserve all access and approval limits.
   - If the researcher is already working, let the current loop continue with the updated queue. Avoid duplicate turns and self-messages.
   - Verify the returned turn and report its observed status. Check for an existing turn before retrying.
2. **Fresh subagent / separate agent context** when thread tools are unavailable and the provider supports isolated execution (without collapsing planning and execution into the same context). Record the provider/context used.
3. **Cross-provider / manual handoff** when no separate execution tool is available. Commit and push permitted branch updates, report the specific capability gap, and provide a concise ready-to-paste handoff prompt naming the branch, commit, first runnable issue, decision criteria, alternatives, and blockers.

Do not block queue work solely because a specific provider, thread tool, or model is unavailable. Scheduling, spending, external outreach, and sharing changes require separate authorization.

## Selecting the next decision

Read research/strategy.md and research/validation-roadmap.md before ranking work.
Use live blockers and P0 through P3 labels, then the current work order for ties.
Name the milestone or decision, the implications of favorable and negative results, and the strongest competing use of effort.
Check prior work. Avoid repeating a review unless new evidence or a distinct decision justifies it.
If repeated reviews change no decision, reassess the portfolio and pursue a different source or mechanism.
Effort targets are provisional. Document justified departures and retain promising new directions.
Preserve review mode and all authorization limits.

## In-loop leadership mode

When delegated by research-loop, act as an independent strategic director. Challenge assumptions and compare opportunities across all tracks, including unconventional evidence-grounded mechanisms and new tracks. Optimize for consequential information gain rather than issue completion. Do not perform substantive research yourself. Persist permitted exploration and decision updates on a dedicated branch and integrate only after validation under AGENTS.md; never modify the researcher's active branch. Verify issue writes and return the recommended next task, alternatives, blockers and links. Run the private Atlas check and return its verified result or blocker with the queue handoff. Respect the remaining shared budget and avoid repeated surveys without new evidence.

## Cycle completion

Run the private backup procedure in AGENTS.md after each pass, including blocked passes. Return verification or the blocker with the handoff.
