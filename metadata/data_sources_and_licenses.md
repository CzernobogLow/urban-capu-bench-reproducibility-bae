# Data Sources and License Notes

_Upstream source boundaries, redistribution notes, and package locations._

---

## 📋 Source inventory

| Source layer | Package location | Role | Public source and license note |
| --- | --- | --- | --- |
| OpenStreetMap-derived Chicago/UIC geometry | `data/processed/buildings_osm.csv`; `data/processed/building_mask.npy`; `data/processed/grid_x_m.npy`; `data/processed/grid_y_m.npy` | Building geometry, local metric grid, and audit mask | OpenStreetMap data are licensed under ODbL and require attribution to OpenStreetMap and contributors.[^1] |
| Array of Things sensor-location metadata | `data/processed/sensors_aot.csv`; `data/processed/scenarios_public.csv` | Sparse sensor-coordinate context and sensor-density views | AoT was a Chicago urban measurement project with public data access links provided by the project site.[^2] This package uses sensor-location metadata, not AoT pollutant time series as plume validation. |
| NOAA/ASOS meteorological records | `data/processed/meteorology_hourly.csv`; scenario-derived wind fields | Meteorological context and wind forcing | NOAA/NCEI Integrated Surface Database and ASOS/AWOS/METAR access points provide public meteorological records.[^3][^4] |
| Controlled source-truth benchmark tasks | `data/processed/`; `tables/` | Source localization, wall leakage, temporal-access, and uncertainty diagnostics | Generated benchmark artifacts over public-data-derived context; source truth is controlled by construction. |
| Generator-mismatch stress tasks | `data/mismatch_tasks/`; `tables/generator_mismatch_*` | Stress tests for plume-shape and obstacle-related mismatch | Frozen processed task definitions and results are included. |
| PPMLES/MUST LES layer | `figures/main/figure4_sparse_observability_stress_public_les.*`; supporting table summaries | Fixed-source sparse-observability stress evidence | The upstream PPMLES/MUST archive is a Zenodo dataset with DOI `10.5281/zenodo.11394347`.[^5] Raw HDF5 archives are not repackaged here. |

## ⚠️ Interpretation boundaries

The processed Urban-CAPU-Bench artifacts support repeated controlled source-truth inverse tasks. PPMLES/MUST supports sparse-observability stress under a fixed source configuration and must not be interpreted as variable-source localization validation.

## 🔗 References

[^1]: OpenStreetMap Foundation. "Copyright and License." https://www.openstreetmap.org/copyright

[^2]: Array of Things. "Array of Things." https://arrayofthings.github.io/

[^3]: NOAA National Centers for Environmental Information. "Global Hourly - Integrated Surface Database." https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database

[^4]: Iowa Environmental Mesonet. "Download ASOS/AWOS/METAR Data." https://mesonet.agron.iastate.edu/request/download.phtml?network=IL_ASOS

[^5]: Lumet, E., Rochoux, M., & Jaravel, T. "PPMLES - Perturbed-Parameter ensemble of MUST Large-Eddy Simulations." Zenodo. https://doi.org/10.5281/zenodo.11394347
