# Release Manifest

_Archive scope for the public Urban-CAPU-Bench reproducibility package._

---

## 📋 Included materials

| Category | Included paths | Purpose |
| --- | --- | --- |
| Processed benchmark artifacts | `data/processed/` | Building mask, local metric grid, sensor metadata, meteorology, and scenario records |
| Stress-task artifacts | `data/mismatch_tasks/` | Generator-mismatch task definitions and observations |
| Processed model outputs | `data/model_outputs/` | Lightweight model-output summaries used by tables |
| Evidence tables | `tables/` | Main and supplementary CSV/Markdown evidence tables |
| Figure files | `figures/main/`, `figures/supplementary/`, `figures/graphical_abstract/` | Final submission figures and graphical abstract |
| Scripts | `code/` | Package verification, table inventory, Figure 3 plotting, and graphical abstract generation |
| Metadata | `metadata/` | Source notes, schema inventory, file manifest, checksums, and compliance notes |
| Manuscript-facing text | `text/` | Data and code availability statement template |

## 🚫 Excluded materials

| Excluded item | Reason |
| --- | --- |
| Raw OpenStreetMap, Array of Things, NOAA/ASOS, and PPMLES/MUST archives | Upstream license, size, and access-boundary constraints |
| Reviewer comments and revision working folders | Not required for reproducing the reported evidence |
| Cover letters, author declarations, and Editorial Manager upload folders | Administrative submission material, not research data |
| LaTeX/PDF build caches | Generated manuscript-build artifacts |
| Training checkpoints and large intermediate tensors | Processed model summaries are included instead |

## 📌 Upload notes

For GitHub, use the contents of this folder as the repository root. For Zenodo, upload either this folder as an archive or connect the GitHub repository to Zenodo after confirming repository metadata, creator names, license, and DOI assignment.

Reserved Zenodo DOI: `10.5281/zenodo.20916255`.
