# Building and Environment Reproducibility Compliance Notes

_Checklist connecting the package to Building and Environment research-data expectations._

---

## 📋 Journal-facing checks

| Requirement or expectation | Package response | Status |
| --- | --- | --- |
| Research data should be deposited in a relevant repository and cited or linked from the article.[^1] | The folder is prepared as a GitHub repository root and Zenodo archive payload. Reserved Zenodo DOI: `10.5281/zenodo.20916255`. | DOI reserved; ready after publication |
| Data availability must be stated at submission.[^1] | `text/data_and_code_availability.md` provides manuscript-ready replacement text. | Ready |
| Figures should be supplied as separate files with logical naming.[^2] | Final figures are archived under `figures/main/`, `figures/supplementary/`, and `figures/graphical_abstract/`. | Ready |
| Tables should remain editable text rather than image-only content.[^2] | Evidence tables are included as CSV and selected Markdown files under `tables/`. | Ready |
| Graphical abstract should be separate, readable, and preferably TIFF/EPS/PDF/MS Office.[^2] | `figures/graphical_abstract/` includes PDF, PNG, and TIFF plus the deterministic Matplotlib source code. | Ready |
| Generative AI artwork is not permitted for submitted figures.[^2] | Graphical abstract provenance states deterministic Python/Matplotlib/GIS-style plotting; no generative image model is used. | Ready |

## 🔍 Public-package audit boundary

This package is suitable for reproducing the reported tables and final figure assets from processed public-data-derived artifacts. It is not a raw-data mirror and does not claim to redistribute restricted upstream archives.

## 🔗 References

[^1]: Elsevier. "Guide for authors - Building and Environment: Research data, data statement, and data linking." https://www.sciencedirect.com/journal/building-and-environment/publish/guide-for-authors

[^2]: Elsevier. "Guide for authors - Building and Environment: Figures, artwork, supplementary material, and graphical abstract." https://www.sciencedirect.com/journal/building-and-environment/publish/guide-for-authors
