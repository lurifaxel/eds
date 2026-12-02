# EDS research initiative

Open, reproducible preclinical research into classical Ehlers-Danlos syndrome, starting with COL5A1 haploinsufficiency. This project does not provide medical advice.

Start with [MISSION.md](MISSION.md), [STATUS.md](STATUS.md), [ROADMAP.md](ROADMAP.md), [TRACKS.md](TRACKS.md), and [AGENTS.md](AGENTS.md). Read the [initial assessment](research/initial-assessment.md) before proposing analyses.

## Reproduce the initial acquisition

Requires Python 3.9 or later and network access to NCBI. No third-party packages are needed.

```sh
python3 scripts/fetch_geo.py
python3 -m unittest discover -s tests -v
```

The script downloads GEO series and sample records into ignored `data/geo/` and records URLs, retrieval times, sizes, and SHA-256 hashes. Files use content hashes in their names. A failed refresh preserves the previous manifest and referenced files. Sample records can contain expression tables. Downloads may change upstream. Compare their hashes with [the recorded run](research/geo-acquisition-2026-12-02.json).

No expression analysis or drug ranking has been performed. See [the protocol](research/analysis-protocol.md) for gates before analysis. Check source terms before redistribution. No repository-wide license has been selected.
