# Published skin TEM image measurement feasibility

**Issue:** [#119](https://github.com/lurifaxel/eds/issues/119). This exploratory image prototype is not a validated assay or biological comparison.

## Question and decision

Can legally reusable published TEM fields support reproducible measurement of collagen-fibril size and shape?

**Decision:** Scale and reuse terms are adequate for a small demo. A fixed per-panel threshold gave close agreement with ten provisional manual ellipses. However, small threshold shifts merged or lost four profiles. This prototype fails its prespecified robustness gate. Do not use it to quantify group differences or treatment effects.

The result supports continuing technical development only on original-resolution fields with expert contours. It does not justify measurement of treatment rescue from published figures.

## Sources and image provenance

Angwin et al. Figure 2 contains three reticular-dermis TEM panels and reports 100 nm scale bars. The figure is openly reusable under CC BY 4.0 [S316]. The downloaded composite is 765 by 468 pixels, 161,021 bytes, with SHA-256 `9ccf2e2d79c69b288a27c4662e03d9ff3cc2ed0e931656e3e7445881a1c5140c`.

Panel A shows a clinically diagnosed cEDS proband with heterozygous COL5A1 c.4414del, p.(Leu1472Serfs*16), predicted to cause haploinsufficiency. Panel B shows a different COL5A1 variant carrier who did not meet clinical cEDS criteria. The article does not support treating these panels as matched groups.

Each panel has its own displayed scale-bar length. Measured lengths were 34 pixels in A, 36 in B, and 28 in C. The corresponding calibration factors are 2.94, 2.78, and 3.57 nm per pixel. Scale-bar measurements are approximate because the figure is a rescaled composite.

Rego et al. provide a semi-automated segmentation method, but tested it on mouse aorta. They state that dispersed skin-fibril orientations need modifications [S317]. This prototype did not copy or claim to reproduce their pipeline.

## Method

The script converts the source to grayscale, estimates a per-panel Otsu threshold, and labels eight-connected dark regions. It compares ten manually placed ellipses with the connected component containing each center. The sample includes five isolated, approximately round profiles from panel A and five from panel B.

The issue's provisional gate required eight of ten profiles to segment, median Dice of at least 0.75, median diameter error no greater than 15%, and all ten profiles to remain within 15% across thresholds shifted by plus or minus ten grayscale levels.

Panel C was a visual stress test. Arrowheads, labels, inset images, scale bars, partial edges, and merged profiles were excluded from manual measurements. The presence of irregular profiles was not used to diagnose a person or classify a sample.

## Results

At the Otsu threshold, all ten selected profiles produced a component. Median Dice against the provisional ellipses was 0.950. Median absolute equivalent-diameter error was 3.34%. These scores apply only to selected near-round, isolated profiles and are not independent validation.

Only six of ten profiles stayed within 15% diameter range across the threshold shifts. A2 changed by 31.9%, B2 by 101.6%, B3 by 78.4%, and B4 disappeared at the lower threshold. The overall robustness gate failed despite good agreement at the central threshold.

Panel C contains large thresholded regions of 5,837 and 5,155 pixels at the central setting. Visual review shows adjacent irregular structures and obscured boundaries. The simple connected-component method cannot separate their profiles reliably, so they were not measured.

The overlay shows the ten manual ellipses in yellow and threshold boundaries in red. Machine-readable measurements and threshold-sensitivity results are saved beside it. The source image and attribution are in the same folder.

![Manual ellipses and threshold boundaries](issue-119-tem/output/manual-vs-threshold-overlay.png)

## Limits

The reference contours are hand-placed ellipses, not independent expert traces. Selecting near-round isolated profiles favors high agreement and under-tests shape metrics. The image is a compressed composite with unknown original acquisition and resampling history. Threshold shifts test cutoff sensitivity only; they do not measure robustness to rescaling, contrast changes, or acquisition differences.

Panels A and B represent different individuals and genotypes. Panel B is not a clinical cEDS case. Panel C's genotype and sampling provenance are not established in the inspected figure. Fibrils within one image are nested observations, not independent biological replicates.

Neither fibril size nor outline alone establishes collagen V content, matrix mechanics, clinical severity, diagnosis, or treatment response. No prevalence, stiffness, or rescue estimate was made.

## Reproduction and follow-up

```sh
uv run --with numpy==2.5.5 --with pillow==13.0.0 python3 scripts/prototype_issue119_tem.py
uv run --with numpy==2.5.5 --with pillow==13.0.0 python3 -m unittest tests/test_issue119_tem_prototype.py
```

The source figure, CC BY attribution, manually placed references, results, and overlay are under [`research/issue-119-tem/`](issue-119-tem/). Pillow 13.0.0 and NumPy 2.5.5 were resolved from PyPI for the recorded run.

Before experimental use, replace compressed figure panels with original-resolution, calibrated images. Include blinded expert traces of both round and irregular profiles, and assess inter-rater agreement. Do not infer patient-level statistics from fibril counts. This desk analysis did not access specimens, contact authors, purchase materials, or run cloud jobs.

## Independent critical review

A separate AI reviewer checked the source interpretation, segmentation metrics, gate logic, and overlay. It found no material errors and confirmed that the no-go is supported within this prototype's scope. It clarified that threshold shifts test cutoff sensitivity only, not robustness to other image transformations or acquisition differences. No numerical priority changed. Qualified laboratory review remains necessary before method adoption.
