#!/usr/bin/env python3
"""Fit or reuse statistical decoders using only the locked training split."""

import argparse
import json
from pathlib import Path

if __package__:
    from scripts.statistical_gse167128_decoder import fit_train_only_artifacts
else:
    from statistical_gse167128_decoder import fit_train_only_artifacts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("preprocessed_npz", type=Path)
    parser.add_argument("artifact_npz", type=Path)
    args = parser.parse_args()
    print(json.dumps(fit_train_only_artifacts(args.preprocessed_npz, args.artifact_npz), indent=2))


if __name__ == "__main__":
    main()
