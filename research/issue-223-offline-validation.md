# Offline validation failures after issue 221

## Decision

[Issue #223](https://github.com/lurifaxel/eds/issues/223) separates dependency failures from two implementation problems.
The exact Poisson interval formula is unchanged.
The backup tests exposed a macOS path-policy bug.
No backup, upload or cloud job was run.

## Reproduction

The repository Python 3.14.5 baseline ran 576 tests.
It had three failures, 48 errors and 27 skips.
Twenty errors and two failures came from backup fixtures under macOS's system temporary prefix.
The remaining errors came from missing NumPy or pysam.
The numerical failure came from missing SciPy.

The Python 3.13.2 environment used NumPy 2.5.5, SciPy 1.18.1, pysam 0.24.1, pyarrow 23.0.1, xlrd 2.0.2 and Pillow 13.0.0.
Its baseline ran 626 tests with two failures, 20 errors and 14 skips.
All failures and errors in that environment came from backup fixtures.
The exact Poisson interval test passed with SciPy installed.

## Corrections

The backup path check now ignores the macOS system prefix only under temporary roots.
These are `/private/var/folders`, `/private/var/tmp` and `/private/tmp`.
Other private path components still cause refusal.
Resolved paths outside the scan directory remain prohibited.
Tests cover temporary paths, private subdirectories and outside-root symlinks.

Missing SciPy now produces an explicit error before writing interval results.
The previous fallback returned NaN values.
Three SciPy-dependent tests skip only when SciPy is unavailable.
The missing-dependency test verifies refusal without output.

## Validation

The Python 3.13.2 environment ran 630 tests with no failures or errors.
Fourteen skips remain for local inputs, optional dependencies or the pinned model environment.
They include six local integration checks and five supplement checks.
The backup suite passed 54 tests.
The gnomAD suite passed eight tests with SciPy.
The bare Python 3.14.5 environment still lacks optional analysis dependencies.
Its remaining errors are not evidence of numerical or backup regressions.

Run the suite in an isolated environment from the repository root.
The pins below describe the validated environment, not every analysis environment.

```sh
uv venv --python 3.13 data/issue-223-validation/venv
uv pip install --python data/issue-223-validation/venv/bin/python \
  -r requirements-issue200-gnomad.txt \
  pysam==0.24.1 pyarrow==23.0.1 xlrd==2.0.2 Pillow==13.0.0
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  data/issue-223-validation/venv/bin/python -m unittest discover -s tests
```

Local integration checks remain opt-in.
The tests use synthetic backup fixtures and mocked remote clients.
No remote backup or upload was authorized or performed.

## Independent review

Independent AI review confirmed the interval formula and targeted tests.
It found the initial macOS exception too broad.
The corrected exception and resolved-path tests passed the follow-up review.
