# Modal cost assessment for CellGemma and decoder work

**Issue:** [#85](https://github.com/lurifaxel/eds/issues/85)  
**Track:** T02  
**Assessed:** 2026-12-04  
**Status:** Provisional planning only. No account, payment, job, upload, or deployment activity occurred.

## Decision

Do not use cloud compute now. The decoder fits local CPU, and CellGemma lacks a defensible held-out benchmark. Prices alone do not justify a run. Reassess after benchmark design, data-use review, and machine-access blockers are resolved.

A future smoke could fit within a few cents under the stated assumptions. That estimate is not a spending ceiling: model downloads, startup, failures, retries, region, taxes, and actual throughput remain unmeasured. The issue therefore does not authorize even a free-credit run.

## Verified pricing

Modal's public [pricing page](https://modal.com/pricing) was checked on 2026-12-04. Prices are USD list rates. Taxes, exchange rates, payment fees, and account eligibility are excluded. Prices can change before approval.

| Resource | Current rate | Notes |
|---|---:|---|
| L4 GPU | $0.000206 / GPU-second | 24 GB GPU memory; throughput is unknown. |
| A10 GPU | $0.000275 / GPU-second | 24 GB GPU memory; no local-to-cloud speed conversion is justified. |
| L40S GPU | $0.000553 / GPU-second | 48 GB GPU memory; Modal recommends it for inference. |
| CPU | $0.0000131 / physical-core-second | One physical core equals two vCPUs. |
| Memory | $0.00000222 / GiB-second | Billed on the greater of request or observed use. |
| Persistent volume | $0.09 / GiB-month | Pricing page lists 1 TiB/month included; do not assume account eligibility. |
| Egress | $0.04 / GiB | Pricing page lists 1 TiB/month included on Starter; excess may be billable. |

The pricing page lists $30/month compute credits on Starter. GPU functions require a valid payment method. Credits are not guaranteed and do not authorize a run. [Modal GPU documentation](https://modal.com/docs/guide/gpu) lists supported SKUs and confirms the payment-method requirement. The pricing page and [region guide](https://modal.com/docs/guide/region-selection) list 1.15x broad-region and 1.75x narrow-region multipliers.

The cost model assumes one GPU, one physical CPU core, and 16 GiB host RAM for inference. The resulting rates are $0.00025462/second on L4, $0.00032362/second on A10, and $0.00060162/second on L40S. The 16 GiB host-RAM request is a planning assumption, not a measured cloud need. GPU RAM is separate.

## Runtime and cost scenarios

These are sensitivity scenarios, not runtime predictions. No Modal throughput measurement exists. The single-prediction smoke uses the measured 4,128-token prompt and a 50-token output cap. Each benchmark prediction is assigned 1/5/15 billed minutes in low/base/high scenarios. These wide assumptions represent unknown throughput and length effects; local speed cannot calibrate them. Shared setup adds three minutes per benchmark stage, including one cold start and idle period.

| Work stage | Low runtime | Base runtime | High runtime |
|---|---:|---:|---:|
| One 50-token smoke, including setup and keepalive | 2 min | 6 min | 16 min |
| 10 conditions, one seed, plus setup | 13 min | 53 min | 153 min |
| 10 conditions, three seeds, plus setup | 33 min | 153 min | 453 min |
| 20 conditions, one seed, plus setup | 23 min | 103 min | 303 min |
| 20 conditions, three seeds, plus setup | 63 min | 303 min | 903 min |
| 100 interventions × 3 seeds, plus 3 min setup | 303 min | 1,503 min | 4,503 min |
| 1,000 interventions × 3 seeds, plus 3 min setup | 3,003 min | 15,003 min | 45,003 min |

The larger screens are illustrative only. They assume one prediction per intervention and seed. They do not establish scientific validity, feasibility, batch throughput, or a proposed experiment.

| Work stage | L4 low / base / high | A10 low / base / high | L40S low / base / high |
|---|---:|---:|---:|
| One smoke | $0.03 / $0.09 / $0.24 | $0.04 / $0.12 / $0.31 | $0.07 / $0.22 / $0.58 |
| 10 conditions, one seed | $0.20 / $0.81 / $2.34 | $0.25 / $1.03 / $2.97 | $0.47 / $1.91 / $5.52 |
| 10 conditions, three seeds | $0.50 / $2.34 / $6.92 | $0.64 / $2.97 / $8.80 | $1.19 / $5.52 / $16.35 |
| 20 conditions, one seed | $0.35 / $1.57 / $4.63 | $0.45 / $2.00 / $5.88 | $0.83 / $3.72 / $10.94 |
| 20 conditions, three seeds | $0.96 / $4.63 / $13.80 | $1.22 / $5.88 / $17.53 | $2.27 / $10.94 / $32.60 |
| 100 interventions × 3 seeds | $4.63 / $22.96 / $68.79 | $5.88 / $29.18 / $87.44 | $10.94 / $54.25 / $162.55 |
| 1,000 interventions × 3 seeds | $45.88 / $229.20 / $687.52 | $58.31 / $291.32 / $873.83 | $108.40 / $541.57 / $1,624.48 |

These totals include the assumed GPU, one CPU core, and 16 GiB RAM. They exclude paid storage, excess egress, regional multipliers, taxes, and failed attempts. Setup includes one modeled idle minute per stage. Multi-container runs change that overhead. One full restart approximately doubles the stage estimate; two restarts approximately triple it. Default GPU preemption may restart work. These estimates assume no restart. Prompt/output changes, batch size, and precision have no measured runtime or accuracy multipliers. Test those factors before relying on any scenario. L4, A10, and L40S prices do not establish which SKU fits the pinned model or maintains acceptable accuracy.

For decoder-only fitting, a CPU-only estimate is more appropriate. At one physical core and 4 GiB RAM, the combined rate is $0.00002198/second. A deliberately padded 1/3/10-minute billed duration costs about $0.0013/$0.0040/$0.0132. The latest local nine-model fit took 4.079 seconds wall time and 2.586 CPU seconds. Cloud startup dominates this toy estimate. No GPU is indicated for this decoder.

## Startup, caches, storage, and cost controls

Modal bills application loading, processing, and the default 60-second post-input keepalive. The keepalive is configurable. GPU functions can be preempted and restarted on the same input; long work should checkpoint and remain idempotent. GPU functions cannot request non-preemptible execution. [Timeouts](https://modal.com/docs/guide/timeouts) default to 300 seconds and may be configured up to 24 hours. Timeout duration can run several seconds long, and each retry gets a fresh timeout. Enforce a strict total wall-time budget in application code.

A future approved run should use a single-container smoke and one explicit SKU. Process one request at a time. Set a short execution timeout and zero or tightly bounded retries. Add a hard application-level deadline and checkpoint outputs. Set a workspace usage budget and a separate spend limit before invocation. Modal documents the workspace budget as a usage cap before credits, while spend limits cap net charges; credit-covered work may continue until the usage cap. Only workspace owners or managers can set them. Verify the settings and behavior before any run. Do not treat a nominal $0 spend limit as a proven zero-usage cap.

Persistent model caching can reduce repeat downloads but incurs volume charges beyond included storage. Modal lists 1 TiB/month included; the actual account plan is unknown. A 20 GiB ephemeral-disk request adds a 1 GiB memory-equivalent request under its documented 20:1 ratio. No disk requirement was measured. Egress beyond the plan allowance is $0.04/GiB. Sweden/EU placement requires accounting for regional pricing and routing. Modal routes function traffic through Virginia by default. Inputs or outputs larger than 2 MiB still use US-East object storage under its region guide.

## Local comparison and model scope

The documented host is an M1 Pro MacBook Pro with 16 GB unified memory. The pinned CellGemma smoke loaded in 11.3 seconds and generated 50 tokens in 101 seconds. Process peak RSS was 2.32 GB; MPS allocation reached 13.08 GB; swap reached about 9.38 of 10.24 GB. This supports cautious smoke feasibility, not a reliable benchmark. The local decoder fit is inexpensive and fast enough for current work.

A separate 24 GB Mac is mentioned in issue #84, but its chip, memory type, availability, and access are unverified. No comparison is defensible until those details are recorded. The MPS allocation is not equivalent to cloud host RAM or GPU memory.

This assessment concerns the repository's pinned older CellGemma setup. Google's current [CellGemma E4B model card](https://huggingface.co/google/cellgemma-e4b) identifies an Apache-2.0 license. That does not establish compatibility or benchmark equivalence. It also does not establish licensing terms for the pinned setup. Review the exact model revision and dependencies before selecting a cloud image.

## Data rights and scientific gate

NCBI says GEO data are accessible without NCBI restrictions, while submitters may claim intellectual-property rights. NCBI cannot grant unrestricted permission. See the [GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html). Dataset-specific cloud-processing rights for GSE167128 were not verified. Do not upload project data until rights and any applicable consent or institutional restrictions are reviewed.

The CellGemma local evaluation used a small truncated output. The decoder evaluation reused validation conditions, and test conditions were already examined in the prior oracle analysis. No independent confirmatory 10–20-condition CellGemma benchmark exists. The cEDS relevance, disease signature, model exposure, and data rights remain unresolved. These scientific gates outweigh a low projected compute price.

## Conditional pilot envelope for owner review

If scientific and data-rights gates pass, a minimal runtime smoke could use one L4 and one physical CPU core. Request 16 GiB host RAM, one 4,128-token prompt, and a 50-token output cap. Restrict it to one request and one container. Set a 16-minute total application deadline and disable application retries.

At current default-region list rates, the 16-minute resource estimate is $0.24. Round the proposed workspace usage limit and spend limit to $1 each. This gives room for limited billing overhead while bounding usage under Modal's documented workspace cap. These settings are proposals only; verify their enforcement and account behavior before any future run.

The 16-minute application deadline does not cap container startup. Configure and verify a separate startup timeout. Modal’s $1 usage cap applies workspace-wide for the billing cycle. It is not reserved for this job, and existing usage may consume it.

The $1 limit is not a guaranteed all-in invoice ceiling. Taxes, region premiums, non-compute charges, and billing behavior require confirmation. A EU-narrow region would increase listed compute pricing by 1.75x. This project has not cleared data-use rights, so this pilot must not run with GSE167128 or other project data until those rights are reviewed. Owner approval and explicit authorization remain required.

## Recommended path

1. Keep decoder fitting local on CPU.
2. Resolve issue #84's second-Mac specifications and access, then repeat a bounded local feasibility check if useful.
3. Define a held-out CellGemma benchmark with verified split membership, a matched decoder, controls, fixed prompt and output lengths, accuracy criteria, and repeated seeds.
4. Check exact dataset and model rights before any upload or cloud processing.
5. If those gates pass, seek explicit approval for one smoke. Document its maximum runtime, region, SKU, usage budget, spend limit, and application deadline. Recheck prices immediately beforehand.

No cloud pilot is proposed for approval now. The numbers are planning estimates, not a spending authorization.

## Sources

- [Modal pricing](https://modal.com/pricing), accessed 2026-12-04.
- [Modal GPU documentation](https://modal.com/docs/guide/gpu), accessed 2026-12-04.
- [NVIDIA L4 specifications](https://www.nvidia.com/en-us/data-center/l4/), accessed 2026-12-04.
- [NVIDIA A10 specifications](https://www.nvidia.com/en-gb/data-center/products/a10-gpu/), accessed 2026-12-04.
- [Modal resource configuration](https://modal.com/docs/guide/resources), accessed 2026-12-04.
- [Modal region selection](https://modal.com/docs/guide/region-selection), accessed 2026-12-04.
- [Modal budgets](https://modal.com/docs/guide/budgets), accessed 2026-12-04.
- [Modal preemption](https://modal.com/docs/guide/preemption), accessed 2026-12-04.
- [Modal timeouts](https://modal.com/docs/guide/timeouts), accessed 2026-12-04.
- [NCBI GEO disclaimer](https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html), accessed 2026-12-04.
- [Google CellGemma E4B model card](https://huggingface.co/google/cellgemma-e4b), accessed 2026-12-04.
