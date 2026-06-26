# Table X. Generator-mismatch stress-test compact summary

Positive gaps mean the masked Gaussian baseline has the lower value. Source-error gaps are in metres; free-air RMSE gaps use the concentration units of the benchmark output fields.

| Stress condition | Perturbation | CAPU error (m) | Masked Gaussian error (m) | Gap: CAPU - Gaussian (m) | Free-air RMSE gap | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| Nominal | none | 2427 | 1400 | 1027 | 0.060 | Gaussian lower on both metrics. |
| Lateral narrow | $\sigma_y \times 0.6$ | 2375 | 1566 | 809 | 0.061 | Gaussian lower on both metrics. |
| Lateral wide | $\sigma_y \times 1.6$ | 2369 | 1320 | 1050 | 0.050 | Gaussian lower on both metrics. |
| Axial short | $\tau \times 0.7$ | 2412 | 1293 | 1119 | 0.060 | Gaussian lower on both metrics. |
| Axial long | $\tau \times 1.5$ | 2392 | 1547 | 844 | 0.051 | Gaussian lower on both metrics. |
| Wind +20 deg | $+20^\circ$ | 2417 | 1413 | 1004 | 0.056 | Gaussian lower on both metrics. |
| Wind -20 deg | $-20^\circ$ | 2316 | 1407 | 909 | 0.058 | Gaussian lower on both metrics. |
| Background gradient | low-frequency | 2703 | 2022 | 680 | 0.034 | Gaussian lower on both metrics. |
| Heavy lateral tail | tail perturbation | 2423 | 1407 | 1017 | 0.058 | Gaussian lower on both metrics. |
| Obstacle shadow | attenuation surrogate | 2428 | 1410 | 1018 | 0.068 | Gaussian lower on both metrics. |
| Sensor noise | 10% active-sensor peak | 2436 | 1480 | 956 | 0.057 | Gaussian lower on both metrics. |


