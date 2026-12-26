# Running the COL5A1 saturation scan on Modal

The scan is 584,034 variants, about 52 hours in one line and about **30 minutes** spread over 102
containers, for roughly **$6** at Modal's published Functions rates. Your Mac only submits the job
and collects the results; the scoring happens in Modal's cloud, so the Mac does no real work and
does not need to stay awake once the run is detached.

Everything below assumes you are in the repository root with the branch checked out.

## Once, to set up

```
pip install modal
modal setup          # opens a browser, links your Modal account
```

## Step 1 — prove it works before spending anything

```
modal run scripts/modal_full_saturation.py --blocks 1
```

This first runs a **known-answer check**: it rescores the 17 positions around the variant whose
effect a laboratory minigene assay actually demonstrated, and requires that variant to come back as
the top hit with a donor gain of +0.868 at chr9:134,754,176 — the same numbers this project measured
locally. If the cloud run disagrees, it stops without scanning anything. Then it does one block of
the real scan, about 30 minutes and roughly 6 cents.

If that prints `agrees: True` and a block with `complete: True`, the pipeline is correct.

## Step 2 — the real run

```
modal run --detach scripts/modal_full_saturation.py
```

**`--detach` is the important word.** Without it, closing the laptop or losing wifi kills the job.
With it, the run belongs to Modal, not to your terminal, and keeps going if the Mac sleeps, moves
network, or shuts down entirely.

## Step 3 — check on it from anywhere

```
modal run scripts/modal_full_saturation.py --progress
```

Prints how many variants are done out of 584,034. Modal's web dashboard shows the same run.

## Step 4 — collect the results

```
modal volume get col5a1-saturation / ./data/issue-205-pseudoexon-scan/full
```

About 160 MB of JSON Lines, one record per variant. It stays in the Modal volume as well, so this is
a copy rather than a move.

## What happens when something goes wrong

The scan is built so that no single failure costs more than a few minutes. In order of what could
break:

| What fails | What happens | What you do |
|---|---|---|
| Your Mac sleeps, or wifi drops | Nothing. A detached run is Modal's, not your terminal's | Nothing |
| You close the terminal | Nothing, if you used `--detach` | Nothing |
| One container crashes or is pre-empted | Modal retries it up to 3 times automatically, with backoff | Nothing |
| A container dies mid-block | Its shard keeps every variant saved so far; a retry resumes from there | Nothing |
| All three retries fail for a block | That block alone is missing; the other 101 are unaffected | Re-run the command: finished blocks are skipped |
| You stop the run deliberately | Everything committed so far is in the volume | Re-run to continue |
| You run out of Modal credit | The run stops where it is; nothing committed is lost | Top up and re-run |
| Modal itself has an outage | Same as above | Re-run later |

Two mechanisms do that work. **The cache is append-only and keyed by position and base**, so
re-running never rescores a variant it already has, and a half-finished block resumes rather than
restarts. **The volume is committed after every 500 variants**, about three minutes of scoring,
because writes to a Modal volume are not durable until committed — without that, a container killed
at minute 29 of 30 would lose all 30.

So the worst case for any single failure is **under three minutes of lost scoring**, and re-running
the same command is always safe. It is idempotent: it costs nothing to run it again on a finished
scan, and it will tell you it is finished.

## One honest caveat

`scripts/modal_full_saturation.py` has **not been run against Modal**. The container this was written
in cannot reach modal.com, so the Modal-specific lines — the decorators, the volume calls, the
entrypoint signature — are written from Modal's documented interface and are unverified. The
arithmetic, the block plan, the resume logic and the known-answer condition are all tested offline
(22 tests), and the known-answer condition was confirmed against real scored data locally. Expect to
debug Modal plumbing, not the science. Step 1 exists precisely so that any such problem shows up for
6 cents rather than $6.
