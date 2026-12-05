#!/usr/bin/env python3
"""Run the frozen, three-condition local CellGemma feasibility pilot."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import resource
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.statistical_gse167128_decoder import load_artifact, parse_signed_tokens, reconstruct_from_tokens, sha256_file


ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "google/cellgemma-e4b"
MODEL_REVISION = "6212145e0131d3744171739ea5232afc6aaa7c76"
MAX_NEW_TOKENS = 50
MAX_ALLOWED_NEW_TOKENS = 128
SEED = 0
TEMPERATURE = 0.7
MAX_WALL_SECONDS = 900
MAX_MPS_BYTES = 14 * 1024**3
PREPROCESSING = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.npz"
PREPROCESSING_METADATA = ROOT / "research/gse167128-results/gse167128_decoder_preprocessing.json"
SPLIT = ROOT / "research/gse167128-results/gse167128_decoder_split.csv"
SAMPLE_MANIFEST = ROOT / "research/gse167128-results/gse167128_sample_manifest.csv"
DECODER = ROOT / "research/gse167128-results/decoder/gse167128_statistical_decoders.npz"
DECODER_METADATA = DECODER.with_suffix(".json")
COMPOUNDS = ROOT / "research/gse167128-cellgemma-pilot-compounds.json"
OUTPUT_DIR = ROOT / "research/gse167128-results/cellgemma-pilot"
PROTOCOL_PATH = ROOT / "research/gse167128-cellgemma-pilot-protocol.md"
PREDECLARED = {
    ("RNAtagTest4", "d13"),
    ("RNAtagTest5", "d37"),
    ("RNAtagTest6", "pair_10"),
}
PUBCHEM_BY_DRUG_ID = {"d13": 11557040, "d37": 11167602, "d76": 5330790, "d68": 5169}
EXPECTED_PERTURBATIONS = {
    "d13": ("Lapatinib (GW-572016) Ditosylate", "finalDrugConcentration.nM", 1000.0),
    "d37": ("Regorafenib (BAY 73-4506)", "finalDrugConcentration.nM", 1000.0),
    "d76": ("JNJ-7706621", "finalDrugConcentration.nM_drug1", 900.0),
    "d68": ("SB202190 (FHPI)", "finalDrugConcentration.nM_drug2", 7500.0),
}


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def select_predeclared_conditions(runs: list[str], names: list[str], splits: list[str]) -> list[tuple[str, str]]:
    eligible = sorted({(run, name) for run, name, split in zip(runs, names, splits) if split == "test"})
    selected = {(run, next(name for candidate_run, name in eligible if candidate_run == run)) for run in sorted({run for run, _ in eligible})}
    if selected != PREDECLARED:
        raise ValueError(f"Locked test partition no longer yields the predeclared cases: {sorted(selected)}")
    return sorted(selected)


def build_ranked_sentence(expression: np.ndarray, genes: list[str], limit: int = 1000) -> str:
    order = [int(i) for i in np.argsort(expression)[::-1] if expression[i] > 0][:limit]
    return " ".join(genes[i] for i in order)


def load_manifest_records() -> dict[tuple[str, str], dict]:
    records = {}
    with SAMPLE_MANIFEST.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            key = row["experiment"], row["condition"]
            if key in PREDECLARED:
                records.setdefault(key, row)
    if set(records) != PREDECLARED:
        raise ValueError("The source sample manifest does not contain every predeclared condition")
    return records


def perturbation_blocks(row: dict, compound_by_cid: dict[int, dict]) -> list[str]:
    if float(row["treatmentDuration.hours"]) != 96.0:
        raise ValueError(f"Unexpected treatment duration for frozen pilot case: {row['treatmentDuration.hours']}")
    blocks = []
    if row.get("drugID"):
        drug_id = row["drugID"]
        cid = PUBCHEM_BY_DRUG_ID.get(drug_id)
        if cid is None:
            raise ValueError(f"No frozen PubChem mapping for source drug identifier {drug_id}")
        expected_name, dose_field, expected_dose = EXPECTED_PERTURBATIONS[drug_id]
        if row.get("Product.Name") != expected_name or float(row[dose_field]) != expected_dose:
            raise ValueError(f"Source metadata changed for frozen perturbation {drug_id}")
        dose_um = float(row["finalDrugConcentration.nM"]) / 1000.0
        blocks.append((row["Product.Name"], cid, dose_um))
    else:
        for name_field, id_field, dose_field in (
            ("Product.Name_drug1", "drugID_drug1", "finalDrugConcentration.nM_drug1"),
            ("Product.Name_drug2", "drugID_drug2", "finalDrugConcentration.nM_drug2"),
        ):
            cid = PUBCHEM_BY_DRUG_ID.get(row.get(id_field, ""))
            if cid is None:
                raise ValueError(f"No frozen PubChem mapping for source drug identifier {row.get(id_field)}")
            expected_name, expected_dose_field, expected_dose = EXPECTED_PERTURBATIONS[row[id_field]]
            if row[name_field] != expected_name or expected_dose_field != dose_field or float(row[dose_field]) != expected_dose:
                raise ValueError(f"Source metadata changed for frozen perturbation {row[id_field]}")
            blocks.append((row[name_field], cid, float(row[dose_field]) / 1000.0))
    formatted = []
    for name, cid, dose_um in blocks:
        compound = compound_by_cid.get(cid)
        if not compound:
            raise ValueError(f"PubChem properties missing for CID {cid}")
        formatted.append(
            f"Drug name: {name}\nDrug SMILES: {compound['CanonicalSMILES']}\nConcentration: {dose_um:g} uM"
        )
    return formatted


def build_prompt(instruction: str, perturbations: list[str], source: str, mean_global: str) -> str:
    return (
        f"{instruction}\n\n"
        + "\n".join(perturbations)
        + f"\n\nSource: {source}\n\nMean Global prediction: {mean_global}\nTarget: "
    )


def _write_json_atomic(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".partial")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_npz_atomic(path: Path, **arrays) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.stem + ".partial.npz")
    np.savez_compressed(temporary, **arrays)
    os.replace(temporary, path)


def _case_paths(run: str, condition: str, output_dir: Path = OUTPUT_DIR) -> tuple[Path, Path]:
    safe = f"{run}_{condition}"
    return output_dir / f"{safe}.json", output_dir / f"{safe}.npz"


def _correlation(left: np.ndarray, right: np.ndarray) -> float | None:
    if float(np.std(left)) == 0 or float(np.std(right)) == 0:
        return None
    return float(np.corrcoef(left, right)[0, 1])


def run(
    max_new_tokens: int = MAX_NEW_TOKENS,
    output_dir: Path = OUTPUT_DIR,
    protocol_path: Path = PROTOCOL_PATH,
    generate_only: bool = False,
    max_wall_seconds: float = MAX_WALL_SECONDS,
    case_filter: str | None = None,
) -> dict:
    if not 1 <= max_new_tokens <= MAX_ALLOWED_NEW_TOKENS:
        raise ValueError(f"max_new_tokens must be between 1 and {MAX_ALLOWED_NEW_TOKENS}")
    output_dir = Path(output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    protocol_path = Path(protocol_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    runtime_start = time.perf_counter()
    cpu_start = time.process_time()
    import torch
    import transformers
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    print("[pilot] validating locked inputs and preparing prompts", flush=True)
    snapshot = Path.home() / ".cache/eds-cellgemma-hf/hub"
    model_dir = snapshot_download(
        MODEL_ID, revision=MODEL_REVISION, cache_dir=str(snapshot), local_files_only=True
    )
    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    model = None
    model_load_seconds = 0.0
    model_load_mps = 0

    controls_path = Path(model_dir) / "controls_sample.json"
    controls = json.loads(controls_path.read_text(encoding="utf-8"))["tahoe"]
    model_genes = [gene.upper() for gene in controls["genes"]]
    mean_delta_doc = json.loads((Path(model_dir) / "decoders/tahoe/mean_delta_global.json").read_text(encoding="utf-8"))
    model_mean_delta = {gene.upper(): float(value) for gene, value in mean_delta_doc.items()}
    with np.load(PREPROCESSING, allow_pickle=False) as data:
        genes = data["genes"].tolist()
        runs, names, splits = data["condition_runs"].tolist(), data["condition_names"].tolist(), data["condition_splits"].tolist()
        selected = select_predeclared_conditions(runs, names, splits)
        if case_filter is not None:
            selected = [case for case in selected if f"{case[0]}/{case[1]}" == case_filter]
            if len(selected) != 1:
                raise ValueError(f"Case filter must select exactly one predeclared case: {case_filter}")
        model_gene_set = set(model_genes)
        common = [gene for gene in genes if gene in model_gene_set and gene in model_mean_delta]
        if len(common) != 17403:
            raise ValueError(f"Expected 17403 assay genes shared with the pinned Tahoe profile, found {len(common)}")
        assay_index = {gene: index for index, gene in enumerate(genes)}
        common_indices = np.asarray([assay_index[gene] for gene in common], dtype=np.int32)
        control_profiles = data["control_profiles"]
        mean_delta_global = data["mean_delta_global"]
        condition_indices = {(run, name): i for i, (run, name) in enumerate(zip(runs, names))}
        # Capture prediction inputs without reading any held-out treatment expression.
        inputs = {
            (run, condition): control_profiles[condition_indices[(run, condition)]].copy()
            for run, condition in selected
        }
        mean_shift = mean_delta_global.copy()
        preprocessing_hash = sha256_file(PREPROCESSING)
    artifact = load_artifact(DECODER)
    manifest = load_manifest_records()
    compound_records = json.loads(COMPOUNDS.read_text(encoding="utf-8"))["records"]
    compounds = {int(row["CID"]): row for row in compound_records}
    provenance_hashes = {
        "runner_code_sha256": sha256_file(Path(__file__)),
        "tokenizer_sha256": sha256_file(Path(model_dir) / "tokenizer.json"),
        "tahoe_controls_sha256": sha256_file(controls_path),
        "tahoe_mean_delta_sha256": sha256_file(Path(model_dir) / "decoders/tahoe/mean_delta_global.json"),
        "compound_records_sha256": sha256_file(COMPOUNDS),
        "split_sha256": sha256_file(SPLIT),
        "sample_manifest_sha256": sha256_file(SAMPLE_MANIFEST),
        "preprocessing_metadata_sha256": sha256_file(PREPROCESSING_METADATA),
        "preprocessing_code_sha256": sha256_file(ROOT / "scripts/prepare_gse167128_decoder.py"),
        "decoder_metadata_sha256": sha256_file(DECODER_METADATA),
        "protocol_sha256": sha256_file(protocol_path),
    }
    instruction = (
        "Examine how the baseline expression profile in 'Source:' responds transcriptionally under the stated perturbation and experimental conditions. "
        "Use the dataset-wide average prediction in 'Mean Global prediction:'. Predict the residual from that mean to the final expression."
    )
    prompt_rows = {}
    for run_name, condition in selected:
        key = run_name, condition
        row = manifest[key]
        condition_i = condition_indices[key]
        control = inputs[key]
        baseline = np.maximum(0.0, control + mean_shift)
        source_sentence = build_ranked_sentence(control[common_indices], common, 1000)
        mean_sentence = build_ranked_sentence(baseline[common_indices], common, 1000)
        prompt = build_prompt(instruction, perturbation_blocks(row, compounds), source_sentence, mean_sentence)
        prompt_rows[key] = {
            "prompt": prompt,
            "prompt_sha256": sha256_text(prompt),
            "control_profile_sha256": hashlib.sha256(control.tobytes()).hexdigest(),
            "source_record": row,
            "treatment_duration_hours": row["treatmentDuration.hours"],
            "control": control,
            "baseline": baseline,
        }

    eos_turn_id = tokenizer.convert_tokens_to_ids("<turn|>")
    eos_ids = {tokenizer.eos_token_id, eos_turn_id}
    package_info = None
    cases = []
    for run_name, condition in selected:
        case_json, case_npz = _case_paths(run_name, condition, output_dir)
        prompt_data = prompt_rows[(run_name, condition)]
        expected_hashes = {
            "prompt_sha256": prompt_data["prompt_sha256"],
            "control_profile_sha256": prompt_data["control_profile_sha256"],
            "mean_delta_global_sha256": hashlib.sha256(mean_shift.tobytes()).hexdigest(),
            "preprocessing_sha256": preprocessing_hash,
            "decoder_sha256": sha256_file(DECODER),
            **provenance_hashes,
        }
        if case_json.exists():
            cached = json.loads(case_json.read_text(encoding="utf-8"))
            cached_hashes = cached.get("input_hashes", {})
            cached_comparable = {key: value for key, value in cached_hashes.items() if key != "runner_code_sha256"}
            expected_comparable = {key: value for key, value in expected_hashes.items() if key != "runner_code_sha256"}
            expected_generation = {"seed": SEED, "do_sample": True, "temperature": TEMPERATURE, "max_new_tokens": max_new_tokens}
            if (cached_comparable != expected_comparable or cached.get("model_revision") != MODEL_REVISION
                    or cached.get("generation") != expected_generation):
                raise ValueError(f"Stale pilot checkpoint cannot be reused: {case_json}")
            if (case_npz.exists() and cached.get("arrays_sha256") == sha256_file(case_npz)
                    and cached.get("ridge_collagen_status") is not None):
                print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] reusing {run_name}/{condition}", flush=True)
                cases.append({"metadata": cached, "arrays_path": case_npz, "json_path": case_json, "cached": True})
                continue
            response = cached["response"]
            truncated = bool(cached["truncated"])
            generation_seconds = cached["generation_seconds"]
        else:
            elapsed = time.perf_counter() - runtime_start
            if elapsed > max_wall_seconds:
                raise TimeoutError(f"Pilot reached its {max_wall_seconds:.0f}-second generation limit")
            if model is None:
                if not torch.backends.mps.is_available():
                    raise RuntimeError("Apple MPS is unavailable; this frozen pilot requires local MPS")
                print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] loading pinned local model", flush=True)
                model_start = time.perf_counter()
                model = AutoModelForCausalLM.from_pretrained(
                    model_dir,
                    device_map={"": "mps"},
                    dtype=torch.bfloat16,
                    quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.bfloat16),
                    local_files_only=True,
                ).eval()
                model_load_seconds = time.perf_counter() - model_start
                model_load_mps = int(torch.mps.driver_allocated_memory())
                if model_load_mps > MAX_MPS_BYTES:
                    raise MemoryError(f"Model load exceeded 14 GiB MPS allocation ({model_load_mps} bytes)")
                package_info = {
                    "python": sys.version.split()[0],
                    "torch": torch.__version__,
                    "transformers": transformers.__version__,
                    "bitsandbytes": __import__("bitsandbytes").__version__,
                    "huggingface_hub": __import__("huggingface_hub").__version__,
                }
                print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] model loaded; MPS {model_load_mps} bytes", flush=True)
            input_ids = tokenizer(
                f"<bos><|turn>user\n{prompt_data['prompt']}<turn|>\n<|turn>model\n",
                return_tensors="pt",
                add_special_tokens=False,
            ).to(model.device)
            torch.manual_seed(SEED)
            print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] generating {run_name}/{condition}", flush=True)
            generation_cpu_start = time.process_time()
            generation_start = time.perf_counter()
            with torch.no_grad():
                outputs = model.generate(
                    **input_ids,
                    max_new_tokens=max_new_tokens,
                    do_sample=True,
                    temperature=TEMPERATURE,
                    pad_token_id=tokenizer.pad_token_id,
                    eos_token_id=list(eos_ids),
                )
            generated_ids = outputs[0, input_ids["input_ids"].shape[1] :]
            generation_seconds = time.perf_counter() - generation_start
            response = tokenizer.decode(generated_ids, skip_special_tokens=True).strip()
            truncated = (
                len(generated_ids) >= max_new_tokens
                and (not len(generated_ids) or int(generated_ids[-1]) not in eos_ids)
            )
            generated_mps = int(torch.mps.driver_allocated_memory())
            generation_cpu_seconds = time.process_time() - generation_cpu_start
            generation_cpu_percent = 100.0 * generation_cpu_seconds / generation_seconds if generation_seconds else None
            print(
                f"[pilot {time.perf_counter() - runtime_start:.1f}s] completed {run_name}/{condition}: "
                f"{len(generated_ids)} tokens in {generation_seconds:.1f}s; MPS {generated_mps} bytes; truncated={truncated}",
                flush=True,
            )
            metadata = {
                "run": run_name,
                "condition": condition,
                "perturbation": prompt_data["source_record"],
                "prompt": prompt_data["prompt"],
                "response": response,
                "generated_tokens": int(len(generated_ids)),
                "truncated": bool(truncated),
                "generation_seconds": generation_seconds,
                "generation_cpu_seconds": generation_cpu_seconds,
                "generation_cpu_utilization_percent": generation_cpu_percent,
                "mps_driver_allocated_bytes": generated_mps,
                "peak_process_rss_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
                "input_hashes": expected_hashes,
                "model_id": MODEL_ID,
                "model_revision": MODEL_REVISION,
                "packages": package_info,
                "generation": {"seed": SEED, "do_sample": True, "temperature": TEMPERATURE, "max_new_tokens": max_new_tokens},
                "wall_time_limit_seconds": max_wall_seconds,
                "created_utc": datetime.now(timezone.utc).isoformat(),
            }
            _write_json_atomic(case_json, metadata)
        ridge = reconstruct_from_tokens(response, prompt_data["control"], artifact, "ridge", truncated=truncated)
        rank = reconstruct_from_tokens(response, prompt_data["control"], artifact, "rank_to_effect", truncated=truncated)
        actual_mps = int(torch.mps.driver_allocated_memory())
        parsed_tokens = parse_signed_tokens(response, artifact["genes"])
        _write_npz_atomic(
            case_npz,
            control=prompt_data["control"],
            mean_shift_baseline=prompt_data["baseline"],
            ridge_expression=ridge["predicted_expression"],
            rank_expression=rank["predicted_expression"],
        )
        metadata = json.loads(case_json.read_text(encoding="utf-8")) if case_json.exists() else {}
        metadata.update({
            "unknown_signed_tokens": parsed_tokens["unknown"],
            "malformed_signed_tokens": parsed_tokens["malformed"],
            "duplicate_tokens": parsed_tokens["duplicates"],
            "ridge_collagen_status": ridge["collagen_v"],
            "rank_collagen_status": rank["collagen_v"],
            "ridge_direction_agreement_fraction": ridge["direction_agreement_fraction"],
            "rank_direction_agreement_fraction": rank["direction_agreement_fraction"],
            "mps_driver_allocated_bytes": actual_mps,
            "peak_process_rss_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
            "arrays_file": str(case_npz.relative_to(ROOT)),
            "arrays_sha256": sha256_file(case_npz),
            "runner_code_sha256": sha256_file(Path(__file__)),
            "tokenizer_sha256": sha256_file(Path(model_dir) / "tokenizer.json"),
        })
        _write_json_atomic(case_json, metadata)
        cases.append({"metadata": metadata, "arrays_path": case_npz, "json_path": case_json, "cached": False})
        if actual_mps > MAX_MPS_BYTES:
            raise MemoryError(f"MPS allocation exceeded 14 GiB ({actual_mps} bytes); completed case checkpoint preserved")
        if time.perf_counter() - runtime_start > max_wall_seconds:
            raise TimeoutError(f"Pilot reached its {max_wall_seconds:.0f}-second generation limit; completed case checkpoints preserved")

    if len(cases) != len(selected):
        raise RuntimeError(f"Expected {len(selected)} completed generations, found {len(cases)}")

    if generate_only:
        case_manifest_paths = [output_dir / f"generation_manifest_{case["json_path"].stem}.json" for case in cases]
        if len(selected) > 1 and all(path.exists() for path in case_manifest_paths):
            case_manifests = [json.loads(path.read_text(encoding="utf-8")) for path in case_manifest_paths]
            total_generation_runtime = sum(float(item["total_pilot_runtime_seconds"]) for item in case_manifests)
            peak_process_rss = max(int(item["peak_process_rss_bytes"]) for item in case_manifests)
            peak_mps = max(int(item["mps_driver_allocated_bytes"]) for item in case_manifests)
            runtime_provenance = [str(path.relative_to(ROOT)) for path in case_manifest_paths]
        else:
            total_generation_runtime = time.perf_counter() - runtime_start
            peak_process_rss = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            peak_mps = int(torch.mps.driver_allocated_memory()) if model is not None else 0
            runtime_provenance = []
        generation_record = {
            "conditions": [case["metadata"] for case in cases],
            "generation_config": {
                "seed": SEED,
                "do_sample": True,
                "temperature": TEMPERATURE,
                "max_new_tokens": max_new_tokens,
            },
            "wall_time_limit_seconds": max_wall_seconds,
            "protocol_sha256": sha256_file(protocol_path),
            "total_pilot_runtime_seconds": total_generation_runtime,
            "peak_process_rss_bytes": peak_process_rss,
            "mps_driver_allocated_bytes": peak_mps,
            "case_runtime_manifests": runtime_provenance,
            "prediction_metrics_evaluated": False,
        }
        if len(selected) == 1:
            manifest_name = "generation_manifest_" + case_json.stem + ".json"
        else:
            manifest_name = "generation_manifest.json"
        _write_json_atomic(output_dir / manifest_name, generation_record)
        print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] generation outputs saved; held-out metrics not accessed", flush=True)
        return generation_record

    # Only after all three generations are checkpointed do we access measured test responses.
    print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] all outputs saved; evaluating metrics", flush=True)
    with np.load(PREPROCESSING, allow_pickle=False) as data:
        truth_profiles = data["treatment_profiles"]
        control_profiles = data["control_profiles"]
        gene_list = data["genes"].tolist()
        mean_shift_global = data["mean_delta_global"]
        condition_indices = {(run, name): i for i, (run, name) in enumerate(zip(data["condition_runs"].tolist(), data["condition_names"].tolist()))}
        panel = [gene for gene in ("COL1A1", "COL1A2", "COL3A1", "FN1", "ACTA2", "CTGF", "SERPINE1", "TGFB1", "HSPA1A", "HMOX1", "ATF4", "DDIT3", "CDKN1A", "MKI67") if gene in gene_list]
        gene_index = {gene: index for index, gene in enumerate(gene_list)}
        scored = []
        for case in cases:
            meta = case["metadata"]
            key = meta["run"], meta["condition"]
            i = condition_indices[key]
            truth = truth_profiles[i]
            control = control_profiles[i]
            observed_delta = truth - control
            arrays = np.load(case["arrays_path"], allow_pickle=False)
            case_json = case["json_path"]
            parsed = parse_signed_tokens(meta["response"], gene_list)
            entry = {
                "run": key[0],
                "condition": key[1],
                "truncated": meta["truncated"],
                "generated_tokens": meta["generated_tokens"],
                "generation_seconds": meta["generation_seconds"],
                "mps_driver_allocated_bytes": meta["mps_driver_allocated_bytes"],
                "peak_process_rss_bytes": meta["peak_process_rss_bytes"],
                "valid_signed_token_occurrences": len(parsed["up"]) + len(parsed["down"]),
                "unique_valid_signed_genes": len({record["gene"] for record in parsed["up"] + parsed["down"]}),
                "unknown_signed_tokens": parsed["unknown"],
                "malformed_signed_tokens": parsed["malformed"],
                "duplicate_tokens": parsed["duplicates"],
                "ridge_collagen_status": meta["ridge_collagen_status"],
                "raw_output_checkpoint": str(case_json.relative_to(ROOT)),
                "raw_output_checkpoint_sha256": sha256_file(case_json),
                "generation_runner_code_sha256": meta.get("runner_code_sha256"),
            }
            token_signs = {record["gene"]: 1 for record in parsed["up"]}
            token_signs.update({record["gene"]: -1 for record in parsed["down"]})
            observed_by_index = {gene: float(observed_delta[gene_index[gene]]) for gene in token_signs}
            comparable = [(token_signs[gene], value) for gene, value in observed_by_index.items() if value != 0]
            entry["direct_signed_token_agreement"] = {
                "genes_with_nonzero_observed_delta": len(comparable),
                "agreement_fraction": float(np.mean([np.sign(actual) == token_sign for token_sign, actual in comparable])) if comparable else None,
                "interpretation": "Exploratory directional agreement for generated genes only; unadjusted RNA changes are not functional effects.",
            }
            for name, prediction in (
                ("no_change", control),
                ("mean_shift", np.maximum(0.0, control + mean_shift_global)),
                ("cellgemma_ridge", arrays["ridge_expression"]),
                ("cellgemma_rank_to_effect", arrays["rank_expression"]),
            ):
                predicted_delta = prediction - control
                entry[name] = {
                    "delta_rmse": float(np.sqrt(np.mean((predicted_delta - observed_delta) ** 2))),
                    "delta_pearson": _correlation(predicted_delta, observed_delta),
                    "ecm_stress_delta_rmse": float(np.sqrt(np.mean((predicted_delta[[gene_index[g] for g in panel]] - observed_delta[[gene_index[g] for g in panel]]) ** 2))),
                    "collagen_v_delta": {
                        gene: float(predicted_delta[gene_index[gene]])
                        for gene in ("COL5A1", "COL5A2")
                    },
                }
            scored.append(entry)
    metric_names = ("no_change", "mean_shift", "cellgemma_ridge", "cellgemma_rank_to_effect")
    summary = {
        method: {
            "mean_condition_delta_rmse": float(np.mean([row[method]["delta_rmse"] for row in scored])),
            "mean_condition_delta_pearson": (
                float(np.mean([row[method]["delta_pearson"] for row in scored if row[method]["delta_pearson"] is not None]))
                if any(row[method]["delta_pearson"] is not None for row in scored)
                else None
            ),
            "mean_condition_ecm_stress_delta_rmse": float(np.mean([row[method]["ecm_stress_delta_rmse"] for row in scored])),
        }
        for method in metric_names
    }
    report = {
        "status": "exploratory; no confirmatory inference",
        "model_id": MODEL_ID,
        "model_revision": MODEL_REVISION,
        "model_load_seconds": model_load_seconds,
        "total_pilot_runtime_seconds": time.perf_counter() - runtime_start,
        "process_cpu_time_seconds": time.process_time() - cpu_start,
        "average_process_cpu_utilization_percent": 100.0 * (time.process_time() - cpu_start) / (time.perf_counter() - runtime_start),
        "model_load_mps_driver_allocated_bytes": model_load_mps,
        "peak_process_rss_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
        "mps_driver_allocated_bytes": int(torch.mps.driver_allocated_memory()) if model is not None else 0,
        "preprocessing_sha256": preprocessing_hash,
        "decoder_sha256": sha256_file(DECODER),
        "protocol_sha256": provenance_hashes["protocol_sha256"],
        "selection_rule": "Lexicographically first locked-test condition in each run, selected without treatment outcomes.",
        "primary_decoder": "ridge, selected by validation delta RMSE; rank-to-effect frozen comparator.",
        "conditions": scored,
        "summary": summary,
        "limitations": [
            "Three test conditions from one non-cEDS donor-derived cell line; all results are exploratory.",
            "The test set was already used in the #81 oracle analysis.",
            "CellGemma chemical pretraining exposure overlap is unknown.",
            "The lapatinib salt hydration state in the experiment is unresolved.",
            "The prompt omits the recorded 96-hour treatment duration.",
            "RNA reconstruction does not measure functional collagen V or matrix repair.",
        ],
    }
    report["generation_config"] = {
        "seed": SEED,
        "do_sample": True,
        "temperature": TEMPERATURE,
        "max_new_tokens": max_new_tokens,
    }
    report["protocol_sha256"] = sha256_file(protocol_path)
    _write_json_atomic(output_dir / "gse167128_cellgemma_pilot_metrics.json", report)
    print(f"[pilot {time.perf_counter() - runtime_start:.1f}s] metrics saved", flush=True)
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-new-tokens", type=int, default=MAX_NEW_TOKENS)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    parser.add_argument("--protocol", type=Path, default=PROTOCOL_PATH)
    parser.add_argument("--generate-only", action="store_true", help="save outputs without accessing held-out treatment responses")
    parser.add_argument("--max-wall-seconds", type=float, default=MAX_WALL_SECONDS)
    parser.add_argument("--case", help="generate one predeclared case in a fresh process, e.g. RNAtagTest4/d13")
    args = parser.parse_args()
    result = run(args.max_new_tokens, args.output_dir, args.protocol, args.generate_only, args.max_wall_seconds, args.case)
    summary = {
        "conditions": len(result["conditions"]),
        "total_pilot_runtime_seconds": result["total_pilot_runtime_seconds"],
        "peak_process_rss_bytes": result["peak_process_rss_bytes"],
        "mps_driver_allocated_bytes": result["mps_driver_allocated_bytes"],
        "prediction_metrics_evaluated": result.get("prediction_metrics_evaluated", True),
    }
    if "summary" in result:
        summary["summary"] = result["summary"]
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
