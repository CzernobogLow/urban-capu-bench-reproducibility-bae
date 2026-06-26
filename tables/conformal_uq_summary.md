# Table X. Cross-strategy conformal source-region calibration

Values are task-weighted means across the 120 held-out sparse-sensor tasks unless otherwise stated. Area fractions use the clipped-area audit geometry.

| Estimator | Region policy | Coverage | Radius (km) | Raw area / domain | Domain-clipped area / domain | Free-air-clipped area / free-air |
|---|---|---:|---:|---:|---:|---:|
| CAPU | reported learned region | 0.050 | -- | 0.063 | 0.056 | 0.055 |
| CAPU | fold conformal | 0.917 | 3.907 | 2.101 | 0.875 | 0.870 |
| CAPU | scenario-cluster conformal | 0.900 | 3.847 | 2.035 | 0.865 | 0.860 |
| Masked Gaussian | fold conformal | 0.900 | 3.158 | 1.372 | 0.762 | 0.749 |
| Masked Gaussian | scenario-cluster conformal | 0.900 | 3.170 | 1.382 | 0.765 | 0.752 |
| Open Gaussian | fold conformal | 0.900 | 3.158 | 1.372 | 0.762 | 0.749 |
| Wind-upwind ray | fold conformal | 0.908 | 3.244 | 1.451 | 0.783 | 0.770 |


