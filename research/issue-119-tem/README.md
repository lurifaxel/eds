# Issue #119 image prototype

This folder contains a small, exploratory measurement demo using a published skin TEM figure. It is not a validated assay.

## Reproduce

The image is committed with source attribution and a verified SHA-256. Run:

```sh
uv run --with numpy==2.5.5 --with pillow==13.0.0 python3 scripts/prototype_issue119_tem.py
uv run --with numpy==2.5.5 --with pillow==13.0.0 python3 -m unittest tests/test_issue119_tem_prototype.py
```

The script writes threshold measurements and an overlay under `output/`. The manual ellipses are provisional annotations, not expert ground truth.

## Source image and reuse

The source is Figure 2 from Angwin et al. (2019), *Genes* 10(10):762, DOI [10.3390/genes10100762](https://doi.org/10.3390/genes10100762). The article states a CC BY 4.0 license. Figure 2 identifies reticular-dermis TEM panels and 100 nm scale bars. See the [publisher article](https://www.mdpi.com/2073-4425/10/10/762) and [PMC copy](https://pmc.ncbi.nlm.nih.gov/articles/PMC6826538/).

The downloaded figure is `images/angwin-2019-figure-2.jpg`. Its dimensions are 765 by 468 pixels, and its SHA-256 is recorded in `output/measurements.json`.

The method comparison is Rego et al. (2023), DOI [10.1093/micmic/ozad116](https://doi.org/10.1093/micmic/ozad116). Its pipeline was tested on mouse aorta, not human skin. The authors warn that dispersed skin fibrils need orientation-aware adaptations.

No source image data were distributed beyond the CC BY figure. No patient measurements, clinical classification, or diagnosis were inferred.
