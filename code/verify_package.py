from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    ".zenodo.json",
    "README.md",
    "LICENSE.md",
    "CITATION.cff",
    "requirements.txt",
    "text/data_and_code_availability.md",
    "metadata/bae_reproducibility_compliance.md",
    "metadata/release_manifest.md",
    "metadata/data_sources_and_licenses.md",
    "metadata/figure_reproduction_manifest.md",
    "metadata/table_schema.csv",
    "metadata/file_manifest.tsv",
    "metadata/checksums_sha256.tsv",
    "data/processed/bench_manifest.json",
    "data/processed/building_mask.npy",
    "data/processed/buildings_osm.csv",
    "data/processed/grid_x_m.npy",
    "data/processed/grid_y_m.npy",
    "data/processed/meteorology_hourly.csv",
    "data/processed/scenarios_public.csv",
    "data/processed/sensors_aot.csv",
    "data/mismatch_tasks/mismatch_task_manifest.csv",
    "data/model_outputs/manifest.json",
    "tables/main_evidence_table.csv",
    "tables/generator_mismatch_compact_table.csv",
    "tables/figure7_cross_strategy_uq_summary.csv",
    "tables/figure7_panel_d_sensor_coverage_area_curve.csv",
    "figures/main/figure1_public_data_benchmark_construction.png",
    "figures/main/figure2_physical_support_localization_tradeoff.png",
    "figures/main/figure3_cross_strategy_uq_coverage_area.png",
    "figures/main/figure4_sparse_observability_stress_public_les.png",
    "figures/supplementary/supplementary_figure_s1_generator_mismatch_stress.png",
    "figures/graphical_abstract/graphical_abstract.png",
]


def main() -> int:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        print("Missing required files:")
        for path in missing:
            print(f"- {path}")
        return 1
    print(f"Package check passed: {len(REQUIRED_FILES)} required files found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
