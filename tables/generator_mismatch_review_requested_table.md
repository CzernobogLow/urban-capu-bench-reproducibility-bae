# Generator-Mismatch Stress Test Compact Table

This table follows the reviewer/advisor requested compact format. Values are derived from `generator_mismatch_summary.csv` using the fixed CAPU reference (`CAPU_full_fixed`) and the masked Gaussian baseline (`masked_gaussian_plume`). Positive gaps mean masked Gaussian has lower mean source-localization error. The frozen experiment manifest uses `axial_long_1p5`, so the axial-long perturbation is reported as `τ × 1.5` rather than the `τ × 1.3` placeholder.

| Stress condition | Perturbation | CAPU error (m) | Masked Gaussian error (m) | Gap: CAPU - Gaussian (m) | Interpretation |
|---|---:|---:|---:|---:|---|
| Nominal | none | 2427 | 1400 | 1027 | Baseline |
| Lateral narrow | σy × 0.6 | 2375 | 1566 | 809 | Gaussian still lower |
| Lateral wide | σy × 1.6 | 2369 | 1320 | 1050 | Gaussian still lower |
| Axial short | τ × 0.7 | 2412 | 1293 | 1119 | Largest gap |
| Axial long | τ × 1.5 | 2392 | 1547 | 844 | Gaussian still lower |
| Wind +20° | +20° | 2417 | 1413 | 1004 | Gaussian still lower |
| Wind -20° | -20° | 2316 | 1407 | 909 | Gaussian still lower |
| Background gradient | low-frequency | 2703 | 2022 | 680 | Smallest gap |
| Heavy lateral tail | tail perturbation | 2423 | 1407 | 1017 | Gaussian still lower |
| Obstacle shadow | attenuation surrogate | 2428 | 1410 | 1018 | Gaussian still lower |
| Sensor noise | 10% active-sensor peak | 2436 | 1480 | 956 | Gaussian still lower |


