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
- For research stratification, follow the proposed 2026 dyadic framework when phenotype and causal variant are established. It does not replace clinical diagnosis or variant interpretation. A variant in an EDS-associated gene alone does not establish that clinical disorder.
- Preserve historical cohort labels and state whether molecular cause, clinical phenotype, and variant mechanism are known. Do not retroactively reclassify participants from incomplete published metadata.
- Do not assume that correcting the primary molecular defect is necessary for functional improvement. Evaluate alternative mechanisms independently, with mechanism-appropriate functional endpoints and adverse-effect controls. Increased collagen V is not a mandatory success criterion for an independent compensation hypothesis.
- State hypotheses, alternatives, falsification criteria, and decision thresholds before analysis. Signature reversal does not prove disease reversal.
- Track source version, access date, licensing, provenance, transformations, and checksums. Do not commit sensitive or restricted data.
- Pin computational environments when analyses require dependencies. Record commands, seeds, inputs, outputs, and software versions.
- Validate scripts with meaningful tests and inspect biological metadata before interpretation. Preserve failed analyses and null findings.
- Never recommend experimental compounds for personal use. Seek appropriate clinical, ethics, and laboratory oversight for human or animal work.

## Local data handling

- Store new source files, private workbooks, and sample-level outputs under the root `data/` directory.
- Use `data/geo/<accession>/` or `data/arrayexpress/<accession>/` for public repository downloads.
- Use `data/issue-<number>-<name>/` for other issue inputs and outputs; use `data/private/` for private or unpublished material.
- Copy user-provided files into local storage. Preserve the originals and their permissions.
- The root `.gitignore` excludes `data/`. Verify with `git check-ignore -v <path>` before using local files.
- Keep raw files and sample-level values out of Git, GitHub comments, pull requests, CI, and cloud jobs.
- Before committing, inspect `git diff --cached --name-only`; stage only code, documentation, and permitted aggregate outputs.
- Record source links, dates, licenses, and checksums without exposing personal paths or sample-level values.
- Read the README's “Local-only data” section for the storage layout and reproduction steps.

## Collaboration and handover

- The mission defines the objective. GitHub issues are the operational queue, not the boundary of permitted research.
- Autonomously identify, prioritize, and pursue new research directions when evidence warrants them. Prefer investigations that reduce consequential scientific uncertainty relative to their resource cost.
- Prioritize work that could materially change scientific conclusions, candidate selection, or experimental decisions. Accessibility alone does not justify an investigation.
- Compare promising approaches across research tracks. Avoid concentrating research on a mechanism merely because it has received the most previous attention.
- Use research task, experiment, and track templates. Keep registries current and link evidence to hypotheses and tasks.
- Use track labels on GitHub issues. Reassess priorities at least quarterly and after material evidence or resource changes.
- Log priority decisions, alternatives, evidence, scores, uncertainty, owner, and review date. Scores are provisional judgments.
- Investigate and report labeled exploratory hypotheses autonomously. Seek independent critical review for material provisional conclusions. Require qualified human review before claiming validated efficacy or starting patient-facing or experimental clinical work.
- Use GitHub issues for actionable work, acceptance criteria, and dependencies. Before undertaking any substantive investigation, create or update an issue with its question, expected information gain, priority, and completion criteria. Minor source checks and preliminary scoping are exempt. Avoid duplicate issues.
- Log the reason for every dropped issue and every source checked and rejected, in `research/lead-exploration.md`.
- Use a separate branch for each substantive research task. Integrate completed work into main using non-fast-forward merges after appropriate review and validation.
- Use independent reviewer subagents for material scientific findings. Scale review effort to significance and uncertainty. Routine changes require only relevant validation.
- PRs are optional. Use them when human approval, external collaboration or unresolved scientific concerns require discussion. Changes to the mission or fundamental guardrails require human approval.
- Record review outcomes, verification, material limitations and expert review needs alongside the relevant findings or in the merge commit.
- Before ending a session, persist findings and negative results, update STATUS.md, and list concrete next actions and blockers.

### Worktree placement and cleanup

- Use the existing checkout for sequential work when safe. Keep a separate branch per research task.
- When isolation is needed, create worktrees under `~/.codex/worktrees/eds/<task>`, never alongside the main checkout in `~/Dev`.
- Before finishing, clean up temporary worktrees created for your task. Run cleanup from a separate, retained checkout.
- Verify remote integration, a clean Git status, and absence of active users, locks, untracked files and valuable ignored files.
- Inspect ignored data explicitly. Git can remove ignored files even when status is clean.
- Preserve local inputs and outputs in the primary checkout's ignored `data/` hierarchy. Verify checksums and permissions without overwriting existing files.
- Remove only integrated, idle, disposable worktrees with `git worktree remove`. Never force removal, delete branches or prune unrelated registrations.
- Keep any worktree with unpublished commits, unresolved data conflicts or uncertain ownership. Record the path and reason in the private handoff.

### Remote persistence

- Create research branches from the latest origin/main and push immediately.
- Persist substantive findings immediately in research branch commits and push them. During active work, check for uncommitted research changes at least every 10 minutes. Commit and push meaningful progress before continuing. Do not wait for a complete investigation or create empty checkpoints.
- Push outstanding research changes before independent review, lengthy computations, task switching, or session termination.
- Mark incomplete and unreviewed findings as provisional. Research branch pushes do not require completed scientific review or integration validation.
- Verify that intended research files are tracked and that checkpoint commits reach the remote. Preserve unrelated work and exclude sensitive or restricted data.
- Never leave meaningful research results exclusively in the local working tree. If pushing fails, record the blocker and attempt recovery before continuing.
- Only integrate into main after required review and validation.
- Finish every completed change by merging its branch into main with --no-ff after required review and validation, pushing main and verifying the remote commit. If blocked, record the blocker and resume integration when resolved.

### Private backup after each cycle

After every research or leadership cycle, including blocked cycles, review new and changed outputs for redistribution rights and confidentiality.
Include reviewed project code, reports and aggregate exports only. Exclude raw sources, individual values, private correspondence, restricted material and uncertain rights.
Create separate safe summaries under ignored `data/issue-<number>-<name>/aggregate.json` when needed. Check Git exclusion first.
Run `~/.hf-cli/venv/bin/python -I ~/.local/share/eds-backup/backup_research_cycle.py --approve path1 path2` with exact reviewed relative paths.
Never use globs for approval. Omit the entire approval option when nothing qualifies. Check the verified receipt before handoff.
A merge hook retries approved snapshots automatically. It cannot approve changes. Report any missing installation or failed verification and retry after correction.
