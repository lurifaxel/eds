#!/usr/bin/env python3
"""List GTEx V10 SuSiE credible sets for COL5A1 across tissues and flag 3' UTR variants (issue #191).

Reads only the public aggregate fine-mapping archive (no individual-level genotypes). The archive
stays under gitignored data/; only the aggregate JSON is committed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import tarfile
from io import BytesIO
from pathlib import Path

ARCHIVE_MD5 = "fc34e5674b6b3026a432dc6b95693ba3"
GENE = "COL5A1"
UTR_START, UTR_END = 134842304, 134844843  # GRCh38, from the #191 UTR frame
NAMED = {134842386: "rs13946", 134842570: "rs12722", 134843036: "rs3196378", 134843197: "rs11103544"}


def md5_file(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def position(variant_id: str) -> int:
    return int(variant_id.split("_")[1])


def main() -> None:
    import pyarrow
    import pyarrow.parquet as pq

    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if md5_file(args.archive) != ARCHIVE_MD5:
        raise SystemExit("archive MD5 does not match the official GCS object metadata")
    tissues = {}
    with tarfile.open(args.archive) as tar:
        for member in tar.getmembers():
            if not member.name.endswith(".parquet"):
                continue
            tissue = member.name.split(".v10.")[0]
            table = pq.read_table(BytesIO(tar.extractfile(member).read()))
            rows = [r for r in table.to_pylist() if r["gene_name"] == GENE]
            if not rows:
                tissues[tissue] = {"credible_set_rows": 0}
                continue
            by_set = {}
            for r in rows:
                by_set.setdefault((r["phenotype_id"], r["cs_id"]), []).append(r)
            entry = {"credible_set_rows": len(rows), "sets": []}
            for (pheno, cs_id), members in sorted(by_set.items()):
                top = max(members, key=lambda r: r["pip"])
                utr = [r for r in members if UTR_START <= position(r["variant_id"]) <= UTR_END]
                entry["sets"].append({
                    "phenotype_id": pheno, "cs_id": cs_id, "cs_size": members[0]["cs_size"],
                    "top_variant": top["variant_id"], "top_pip": round(top["pip"], 6),
                    "members_in_3utr": [
                        {"variant_id": r["variant_id"], "pip": round(r["pip"], 6), "af": r["af"], "afc": r["afc"], "afc_se": r["afc_se"],
                         "named": NAMED.get(position(r["variant_id"]))}
                        for r in sorted(utr, key=lambda r: -r["pip"])
                    ],
                })
            tissues[tissue] = entry
    out = {
        "issue": 191, "gene": GENE, "archive_md5": ARCHIVE_MD5, "pyarrow": pyarrow.__version__,
        "named_positions_grch38": {str(k): v for k, v in NAMED.items()},
        "tissues_with_a_col5a1_credible_set": sorted(t for t, e in tissues.items() if e["credible_set_rows"]),
        "tissues_examined": len(tissues),
        "tissues": tissues,
    }
    args.output.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
