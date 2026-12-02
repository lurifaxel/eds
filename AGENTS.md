# Agent instructions

## Start every session

- Read MISSION.md, STATUS.md, ROADMAP.md, TRACKS.md, the decision log, and relevant research documents and registries. Do not rely on conversation history.
- Inspect repository state and existing files before editing. Follow applicable instructions and preserve unrelated work.
- Select a bounded task and record assumptions, dependencies, and expected outputs.

## Research standards

- Separate established facts, experimental observations, predictions, and untested hypotheses. State species, cell type, genotype, and context.
- Verify primary publications, database records, dataset identifiers, and links directly. Cite exact sources for each substantive claim.
- Record contrary evidence, uncertainty, limitations, and negative results. Never invent citations, data, methods, results, or mechanisms.
- Distinguish COL5A1 haploinsufficiency from dominant-negative variants. Expression alone does not establish functional collagen production.
- State hypotheses, alternatives, falsification criteria, and decision thresholds before analysis. Signature reversal does not prove disease reversal.
- Track source version, access date, licensing, provenance, transformations, and checksums. Do not commit sensitive or restricted data.
- Pin computational environments when analyses require dependencies. Record commands, seeds, inputs, outputs, and software versions.
- Validate scripts with meaningful tests and inspect biological metadata before interpretation. Preserve failed analyses and null findings.
- Never recommend experimental compounds for personal use. Seek appropriate clinical, ethics, and laboratory oversight for human or animal work.

## Collaboration and handover

- The mission defines the objective. GitHub issues are the operational queue, not the boundary of permitted research.
- Autonomously identify, prioritize, and pursue new research directions when evidence warrants them. Prefer investigations that reduce consequential scientific uncertainty relative to their resource cost.
- Use research task, experiment, and track templates. Keep registries current and link evidence to hypotheses and tasks.
- Use track labels on GitHub issues. Reassess priorities at least quarterly and after material evidence or resource changes.
- Log priority decisions, alternatives, evidence, scores, uncertainty, owner, and review date. Scores are provisional judgments.
- Investigate and report labeled exploratory hypotheses autonomously. Seek independent critical review for material provisional conclusions. Require qualified human review before claiming validated efficacy or starting patient-facing or experimental clinical work.
- Use GitHub issues for actionable work, acceptance criteria, and dependencies. Avoid duplicate issues.
- Use a separate branch for each substantive research task. Integrate completed work into main using non-fast-forward merges after appropriate review and validation.
- Use independent reviewer subagents for material scientific findings. Scale review effort to significance and uncertainty. Routine changes require only relevant validation.
- PRs are optional. Use them when human approval, external collaboration or unresolved scientific concerns require discussion. Changes to the mission or fundamental guardrails require human approval.
- Record review outcomes, verification, material limitations and expert review needs alongside the relevant findings or in the merge commit.
- Before ending a session, persist findings and negative results, update STATUS.md, and list concrete next actions and blockers.

### Remote persistence

- Create research branches from the latest origin/main and push immediately.
- Commit and push meaningful checkpoints as work progresses, preferably at least every 10 minutes when new work exists. Do not wait for a complete investigation.
- Push outstanding research changes before independent review, lengthy computations, task switching, or session termination.
- Mark incomplete and unreviewed findings as provisional. Research branch pushes do not require completed scientific review or integration validation.
- Verify that intended research files are tracked and that checkpoint commits reach the remote. Preserve unrelated work and exclude sensitive or restricted data.
- Never leave meaningful research results exclusively in the local working tree. If pushing fails, record the blocker and attempt recovery before continuing.
- Only integrate into main after required review and validation.
