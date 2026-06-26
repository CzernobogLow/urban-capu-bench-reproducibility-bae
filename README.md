# Urban-CAPU-Bench Reproducibility Package

_Public reproducibility materials for the Building and Environment submission._

---

## 📋 Overview

This repository contains the processed data, result tables, figure assets, and lightweight scripts needed to reproduce the evidence reported in the Urban-CAPU-Bench manuscript prepared for _Building and Environment_.

The package follows the journal's research-data expectation that data supporting the work should be deposited in a relevant repository, cited, and linked from the article when possible.[^1] It intentionally excludes raw upstream archives whose redistribution is constrained by license, size, or access terms.

Archive DOI: [10.5281/zenodo.20916255](https://doi.org/10.5281/zenodo.20916255). This DOI is reserved in Zenodo and becomes active when the upload is published.

## 📦 Package contents

| Directory | Contents | Public-release role |
| --- | --- | --- |
| `code/` | Verification, table inventory, Figure 3 plotting, and graphical abstract scripts | Re-run package checks and regenerate selected figures |
| `data/processed/` | Processed building geometry, raster mask, grid coordinates, sensor metadata, meteorology, and scenario records | Reproduce benchmark context and plotted evidence |
| `data/mismatch_tasks/` | Frozen generator-mismatch task definitions and sensor observations | Reproduce mismatch stress summaries |
| `data/model_outputs/` | Processed model-output JSON summaries | Reproduce main evidence and diagnostic tables |
| `tables/` | Manuscript and supplementary CSV/Markdown evidence tables | Reproduce reported values and figure panels |
| `figures/main/` | Final main manuscript figures in submission naming | Archive final visual evidence |
| `figures/supplementary/` | Supplementary Figure S1 in submission naming | Archive supplementary visual evidence |
| `figures/graphical_abstract/` | Graphical abstract outputs and source-generated provenance | Archive separate graphical abstract material |
| `metadata/` | Source notes, schemas, checksums, file manifest, and B&E compliance notes | Make the archive auditable |
| `text/` | Data and code availability text for manuscript updating | Keep repository and manuscript statements synchronized |

## ⚙️ Minimal reproduction

Create a Python environment and install the lightweight dependencies:

```bash
pip install -r requirements.txt
```

Run the built-in package check and table inventory:

```bash
python code/verify_package.py
python code/summarize_tables.py
```

Regenerate the quantitative coverage-area figure used as main Figure 3:

```bash
python code/plot_figure3_cross_strategy_uq_coverage_area.py
```

Regenerate the graphical abstract from processed local metric coordinates and result tables:

```bash
python code/create_graphical_abstract.py
```

## 🔄 Reproducibility workflow

```mermaid
flowchart LR
    accTitle: Reproducibility Package Workflow
    accDescr: Processed public-data-derived artifacts feed tables, figures, manifests, and archive-ready outputs for GitHub and Zenodo.

    processed_data[📥 Processed data] --> result_tables[📊 Result tables]
    model_outputs[📦 Model outputs] --> result_tables
    result_tables --> figures[📊 Final figures]
    processed_data --> figures
    result_tables --> checks[🔍 Verification scripts]
    figures --> archive([✅ GitHub and Zenodo archive])
    checks --> archive
    metadata[📝 Metadata and checksums] --> archive

    classDef data fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e3a5f
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    classDef audit fill:#f3f4f6,stroke:#6b7280,stroke-width:2px,color:#1f2937

    class processed_data,model_outputs,result_tables data
    class figures,archive output
    class checks,metadata audit
```

## 📚 Upstream data boundaries

Public upstream sources include OpenStreetMap-derived Chicago/UIC building geometry, Array of Things sensor-location metadata, NOAA/ASOS meteorological records, and the PPMLES/MUST large-eddy-simulation archive. This repository includes processed artifacts and source notes, not raw upstream archives.

The most important boundary is interpretive: Urban-CAPU-Bench supplies controlled source-truth inverse tasks, while PPMLES/MUST is used only as fixed-source sparse-observability stress evidence.

## 🔐 License

Code in this repository is released under the MIT License. Processed data tables, figures, metadata, and manuscript-facing text are released under CC BY 4.0 unless a file or upstream source note states otherwise.

Users are responsible for respecting the original access, attribution, and license terms of OpenStreetMap, Array of Things, NOAA/ASOS, and PPMLES/MUST when retrieving or reusing raw upstream data.

## 🔗 References

[^1]: Elsevier. "Guide for authors - Building and Environment." _ScienceDirect_. https://www.sciencedirect.com/journal/building-and-environment/publish/guide-for-authors
