#!/usr/bin/env python3
"""Prototype simple collagen-profile segmentation for issue #119."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_IMAGE = ROOT / "research/issue-119-tem/images/angwin-2019-figure-2.jpg"
DEFAULT_REFERENCE = ROOT / "research/issue-119-tem/manual-reference.json"
DEFAULT_OUTPUT = ROOT / "research/issue-119-tem/output"
EXPECTED_IMAGE_SHA256 = "9ccf2e2d79c69b288a27c4662e03d9ff3cc2ed0e931656e3e7445881a1c5140c"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def otsu_threshold(gray: np.ndarray) -> int:
    """Return the lowest grayscale threshold maximizing between-class variance."""
    histogram = np.bincount(gray.astype(np.uint8).ravel(), minlength=256).astype(np.float64)
    total = histogram.sum()
    levels = np.arange(256, dtype=np.float64)
    cumulative = np.cumsum(histogram)
    cumulative_mean = np.cumsum(histogram * levels)
    global_mean = cumulative_mean[-1]
    denominator = cumulative * (total - cumulative)
    numerator = (global_mean * cumulative - cumulative_mean * total) ** 2
    score = np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator > 0)
    return min(255, int(np.argmax(score)) + 1)


def label_components(mask: np.ndarray) -> tuple[np.ndarray, dict[int, dict[str, int]]]:
    """Label eight-connected dark regions without an image-processing dependency."""
    height, width = mask.shape
    labels = np.zeros((height, width), dtype=np.int32)
    stats: dict[int, dict[str, int]] = {}
    next_label = 0
    for row, col in zip(*np.nonzero(mask)):
        if labels[row, col]:
            continue
        next_label += 1
        labels[row, col] = next_label
        stack = [(int(row), int(col))]
        area = 0
        min_row = max_row = int(row)
        min_col = max_col = int(col)
        while stack:
            y, x = stack.pop()
            area += 1
            min_row, max_row = min(min_row, y), max(max_row, y)
            min_col, max_col = min(min_col, x), max(max_col, x)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if (0 <= ny < height and 0 <= nx < width
                            and mask[ny, nx] and labels[ny, nx] == 0):
                        labels[ny, nx] = next_label
                        stack.append((ny, nx))
        stats[next_label] = {
            "area_px": area,
            "min_x": min_col,
            "max_x": max_col,
            "min_y": min_row,
            "max_y": max_row,
        }
    return labels, stats


def ellipse_mask(shape: tuple[int, int], center: tuple[int, int], radii: tuple[float, float]) -> np.ndarray:
    height, width = shape
    cx, cy = center
    rx, ry = radii
    yy, xx = np.ogrid[:height, :width]
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0


def equivalent_diameter(area_px: int | float) -> float:
    return 2.0 * math.sqrt(float(area_px) / math.pi)


def compare_profile(
    gray: np.ndarray,
    profile: dict[str, Any],
    panel: dict[str, Any],
    threshold: int,
) -> dict[str, Any]:
    x0, y0, x1, y1 = panel["region_xyxy"]
    crop = gray[y0:y1, x0:x1]
    labels, stats = label_components(crop < threshold)
    global_x, global_y = profile["center_xy"]
    local_x, local_y = global_x - x0, global_y - y0
    component_id = int(labels[local_y, local_x])
    manual = ellipse_mask(gray.shape, tuple(profile["center_xy"]), tuple(profile["radii_px"]))
    manual_area = int(manual.sum())
    result: dict[str, Any] = {
        "profile_id": profile["id"],
        "panel": profile["panel"],
        "manual_center_xy": profile["center_xy"],
        "manual_radii_px": profile["radii_px"],
        "manual_area_px": manual_area,
        "manual_equivalent_diameter_px": equivalent_diameter(manual_area),
        "threshold": threshold,
        "component_found": component_id != 0,
    }
    if component_id == 0:
        return result
    component = labels == component_id
    auto_area = int(component.sum())
    intersection = int(np.logical_and(manual[y0:y1, x0:x1], component).sum())
    dice = 2.0 * intersection / (manual_area + auto_area)
    auto_diameter = equivalent_diameter(auto_area)
    manual_diameter = equivalent_diameter(manual_area)
    result.update({
        "component_area_px": auto_area,
        "component_equivalent_diameter_px": auto_diameter,
        "component_equivalent_diameter_nm": auto_diameter * panel["scale_bar_nm"] / panel["scale_bar_pixels"],
        "manual_equivalent_diameter_nm": manual_diameter * panel["scale_bar_nm"] / panel["scale_bar_pixels"],
        "diameter_absolute_error_percent": abs(auto_diameter - manual_diameter) / manual_diameter * 100.0,
        "dice": dice,
        "component_bbox_global_xyxy": [
            stats[component_id]["min_x"] + x0,
            stats[component_id]["min_y"] + y0,
            stats[component_id]["max_x"] + x0 + 1,
            stats[component_id]["max_y"] + y0 + 1,
        ],
    })
    return result


def run(image_path: Path, reference_path: Path, output_dir: Path) -> dict[str, Any]:
    observed_hash = sha256_file(image_path)
    if observed_hash != EXPECTED_IMAGE_SHA256:
        raise ValueError(f"Unexpected source image SHA-256: {observed_hash}")
    reference = json.loads(reference_path.read_text(encoding="utf-8"))
    image = Image.open(image_path).convert("L")
    gray = np.asarray(image)
    if gray.shape != (468, 765):
        raise ValueError(f"Unexpected source image shape: {gray.shape}")

    thresholds = {}
    per_panel = {}
    all_results = {}
    for panel_name, panel in reference["panels"].items():
        x0, y0, x1, y1 = panel["region_xyxy"]
        panel_gray = gray[y0:y1, x0:x1]
        base_threshold = otsu_threshold(panel_gray)
        per_panel[panel_name] = {
            "region_xyxy": panel["region_xyxy"],
            "otsu_threshold": base_threshold,
            "scale_bar_pixels": panel["scale_bar_pixels"],
            "scale_bar_nm": panel["scale_bar_nm"],
            "nm_per_pixel": panel["scale_bar_nm"] / panel["scale_bar_pixels"],
        }
        thresholds[panel_name] = base_threshold
        for offset in reference["threshold_offsets"]:
            threshold = max(0, min(255, base_threshold + offset))
            component_labels, component_stats = label_components(panel_gray < threshold)
            largest = sorted(
                (record["area_px"] for record in component_stats.values()), reverse=True
            )[:5]
            per_panel[panel_name].setdefault("threshold_sensitivity", {})[str(offset)] = {
                "threshold": threshold,
                "connected_component_count": len(component_stats),
                "largest_component_areas_px": largest,
            }
            all_results[(panel_name, offset)] = [
                compare_profile(gray, profile, panel, threshold)
                for profile in reference["profiles"]
                if profile["panel"] == panel_name
            ]

    central_rows = [row for key, rows in all_results.items() if key[1] == 0 for row in rows]
    area_errors = [row["diameter_absolute_error_percent"] for row in central_rows if "dice" in row]
    dice_values = [row["dice"] for row in central_rows if "dice" in row]
    threshold_stability = []
    for panel_name in reference["panels"]:
        rows_by_offset = {
            offset: {row["profile_id"]: row for row in all_results[(panel_name, offset)]}
            for offset in reference["threshold_offsets"]
        }
        for profile in (p for p in reference["profiles"] if p["panel"] == panel_name):
            profile_rows = [rows_by_offset[offset][profile["id"]] for offset in reference["threshold_offsets"]]
            values = [row.get("component_equivalent_diameter_nm") for row in profile_rows]
            recovered = all(value is not None for value in values)
            relative_range = (
                (max(values) - min(values)) / values[reference["threshold_offsets"].index(0)]
                if recovered else None
            )
            threshold_stability.append({
                "profile_id": profile["id"],
                "recovered_at_all_thresholds": recovered,
                "relative_diameter_range": relative_range,
                "stable_within_15_percent": bool(recovered and relative_range <= 0.15),
            })
    recovered_count = sum(row["component_found"] for row in central_rows)
    stable_count = sum(row["stable_within_15_percent"] for row in threshold_stability)
    gates = {
        "at_least_8_of_10_components_recovered_at_otsu": recovered_count >= 8,
        "median_dice_at_least_0_75": bool(dice_values and float(np.median(dice_values)) >= 0.75),
        "median_diameter_error_at_most_15_percent": bool(area_errors and float(np.median(area_errors)) <= 15.0),
        "all_10_reference_profiles_stable_within_15_percent_at_threshold_offsets": stable_count == 10,
        "overall_pass": (
            recovered_count >= 8 and dice_values and float(np.median(dice_values)) >= 0.75
            and area_errors and float(np.median(area_errors)) <= 15.0 and stable_count == 10
        ),
    }
    thresholds_output = {
        panel: {
            "base": thresholds[panel],
            "offsets": {
                str(offset): all_results[(panel, offset)] for offset in reference["threshold_offsets"]
            },
        }
        for panel in reference["panels"]
    }
    result = {
        "status": "exploratory image-feasibility prototype",
        "source_image_sha256": observed_hash,
        "source_dimensions_px": [image.width, image.height],
        "software": {"python": platform.python_version(), "numpy": np.__version__, "pillow": Image.__version__},
        "method": "per-panel Otsu grayscale threshold, eight-connected components, manually placed ellipse reference",
        "manual_reference_status": reference["status"],
        "panels": per_panel,
        "threshold_sensitivity_and_profiles": thresholds_output,
        "manual_reference_summary": {
            "profile_count": len(central_rows),
            "segmented_count": recovered_count,
            "median_dice": float(np.median(dice_values)) if dice_values else None,
            "median_absolute_diameter_error_percent": float(np.median(area_errors)) if area_errors else None,
            "threshold_stable_count": stable_count,
            "threshold_stability": threshold_stability,
            "gates": gates,
        },
        "exclusions": reference["exclusions"],
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "measurements.json").write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    overlay = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(overlay)
    for panel_name, panel in reference["panels"].items():
        x0, y0, x1, y1 = panel["region_xyxy"]
        crop = gray[y0:y1, x0:x1]
        labels, _ = label_components(crop < thresholds[panel_name])
        for profile in (p for p in reference["profiles"] if p["panel"] == panel_name):
            cx, cy = profile["center_xy"]
            rx, ry = profile["radii_px"]
            draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(255, 230, 0), width=1)
            component_id = int(labels[cy - y0, cx - x0])
            if component_id:
                component = labels == component_id
                for yy, xx in zip(*np.nonzero(component)):
                    if any(
                        ny < 0 or nx < 0 or ny >= component.shape[0] or nx >= component.shape[1]
                        or not component[ny, nx]
                        for ny, nx in ((yy - 1, xx), (yy + 1, xx), (yy, xx - 1), (yy, xx + 1))
                    ):
                        overlay.putpixel((xx + x0, yy + y0), (255, 0, 0))
            draw.text((cx + rx, cy - ry), profile["id"], fill=(0, 255, 255), stroke_width=1, stroke_fill=(0, 0, 0))
    overlay.save(output_dir / "manual-vs-threshold-overlay.png")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", type=Path, default=DEFAULT_IMAGE)
    parser.add_argument("--reference", type=Path, default=DEFAULT_REFERENCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = run(args.image, args.reference, args.output)
    summary = result["manual_reference_summary"]
    print(json.dumps({"status": result["status"], "panels": result["panels"], "manual_reference_summary": summary}, indent=2))


if __name__ == "__main__":
    main()
