# Figure Reproduction Manifest

_Mapping from final Building and Environment submission figures to package data and code._

---

## 📊 Figure inventory

| Manuscript item | Archived figure files | Supporting data | Supporting code | Notes |
| --- | --- | --- | --- | --- |
| Figure 1 | `figures/main/figure1_public_data_benchmark_construction.*` | `data/processed/`; `metadata/data_sources_and_licenses.md` | Static final schematic; provenance in submission package | Public-data construction schematic derived from processed benchmark context |
| Figure 2 | `figures/main/figure2_physical_support_localization_tradeoff.*` | `tables/main_evidence_table.csv`; `tables/physical_validity_*`; `tables/source_error_*` | Processed table generation retained through included outputs | Physical support and source-localization tradeoff |
| Figure 3 | `figures/main/figure3_cross_strategy_uq_coverage_area.*` | `tables/figure7_cross_strategy_uq_summary.csv`; `tables/figure7_sensor_conditional_uq.csv`; `tables/figure7_panel_d_sensor_coverage_area_curve.csv` | `code/plot_figure3_cross_strategy_uq_coverage_area.py` | Coverage-area and source-region burden analysis |
| Figure 4 | `figures/main/figure4_sparse_observability_stress_public_les.*` | `tables/generator_mismatch_*`; `metadata/data_sources_and_licenses.md` | Static final assembly; PPMLES/MUST source boundary documented | Fixed-source sparse-observability stress evidence |
| Supplementary Figure S1 | `figures/supplementary/supplementary_figure_s1_generator_mismatch_stress.*` | `data/mismatch_tasks/`; `tables/generator_mismatch_*` | Processed table generation retained through included outputs | Generator-mismatch stress diagnostic |
| Graphical abstract | `figures/graphical_abstract/graphical_abstract.*` | `data/processed/`; `tables/main_evidence_table.csv`; `tables/figure7_cross_strategy_uq_summary.csv` | `code/create_graphical_abstract.py` | Deterministic Matplotlib/GIS-style visual, not generative artwork |

## 📌 Notes

Some submission schematics are archived as final static assets because they integrate explanatory design, processed data provenance, and manuscript layout decisions. Their quantitative support is preserved in `tables/` and `metadata/`.
