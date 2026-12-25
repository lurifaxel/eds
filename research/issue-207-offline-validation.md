# Offline validation and local inputs

## Baseline

The clean baseline ran 310 tests with seven failures, eight errors and six skips.
The environment lacked optional Torch, Pillow and xlrd.
Local GSE246562 inputs and caches were absent. Four #148 checks also required local inputs.
The #70 byte comparison included the Python version recorded at generation.
The #151 R script required a data directory before creating any output.

## Changes

Local input checks now require explicit opt-in. Missing optional libraries skip only their associated test modules.
The #70 comparison preserves recorded Python provenance while checking all other serialized results.
The #151 script resolves output paths before checking repository boundaries.
Regression tests cover relative paths and symlinks. No analysis method changed.

## Validation

The expanded offline environment used Python 3.13, NumPy, SciPy, pysam, pyarrow, Pillow and xlrd.
R and edgeR were available. Torch and the pinned CellGemma environment were not installed.
Run `python3 -m unittest discover -s tests -v` from the repository root.
Local integration checks need their documented source files and caches.
Set `EDS_RUN_LOCAL_INTEGRATION=1` to run the #148 and #127 input-dependent checks.
Missing files then fail rather than silently skipping those checks.
Other local supplements and model tests retain their existing environment gates.

The full offline suite ran 426 tests with 13 skips and no failures or errors. Optional tests and unavailable local inputs remain unverified.
The model environment is required for decoder tests. No cloud jobs ran.
Use the repository's requirements files for the relevant analysis environment.
Do not install every analysis lock into one environment. Some pins differ between projects.

## Independent review

Independent AI review identified a path-check bypass for nonexistent output paths.
The fix resolves existing ancestors and tests relative and symlink paths.
The reviewer found the local-input gates appropriately scoped.

The follow-up review verified the path fix. All six targeted R tests passed.
No material issue remained within the reviewed scope.
