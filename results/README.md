# Benchmark results

[Model comparison (CSV)](benchmarks.csv) · [Temperature series (CSV)](temperature-series.csv) · [Paper and Supporting Information](https://doi.org/10.1002/mgea.70091)

The benchmark pairs 18 potentials with three materials: Ga, In and eutectic Ga–In (EGaIn). Filter by `system`, then sort by the error for your target property. `paper_model` identifies the potential in the paper; `model_dir` locates its [weights](../NEP_train/2_nep_txt/).

## Closest melting point by material

| Material | Potential | Simulated, mean ± SD (K) | Experiment (K) | Simulated − experiment (K) |
| :-- | :-- | --: | --: | --: |
| Ga | [LDA(3)](../NEP_train/2_nep_txt/lda-EF-1-2/nep.txt) | 305.00 ± 1.97 | 303 | +2.00 |
| In | [PBE+D3(3)](../NEP_train/2_nep_txt/pbe+d3-EF-1-2/nep.txt) | 421.38 ± 2.53 | 430 | −8.62 |
| EGaIn | [LDA(2)](../NEP_train/2_nep_txt/lda-EF-1-1/nep.txt) | 286.54 ± 1.35 | 288.85 | −2.31 |

Each row gives the closest of the 18 predictions for that material (Fig. 9; Table S4). Mean and SD describe the temperature over the final 100 ps of coexistence. The [EGaIn cell](../GPUMD/2_Tm/mp-EGaIn/model.xyz) contains 15,552 Ga and 2,916 In atoms; its reference is the experimental eutectic temperature.

## How to read the CSVs

**[Model comparison](benchmarks.csv)** — 54 rows. `tm_K`, `tm_sd_K` and `tm_ref_K` are the simulated mean, trajectory standard deviation and experimental melting point in kelvin. Errors are absolute percentages, rounded to four decimal places.

| Error column | Comparison |
| :-- | :-- |
| `tm_error_pct` | `100 × abs(tm_K − tm_ref_K) / tm_ref_K`. |
| `density_error_pct` | Mean over temperatures matched to the nearest experimental density measurement within 5 K (Fig. 10). |
| `rdf_peak_error_pct` | `100 × abs(Δr) / r_ref`, using the tabulated shift of the first radial distribution function peak (Fig. 10). |
| `diffusion_error_pct` | Mean over temperatures within the reference range, using linear interpolation. The references are experimental for Ga and In and [simulation data](https://doi.org/10.1088/1674-1056/adc661) for EGaIn (Fig. 10). |

Three signed melting-point differences calculated from the tabulated temperatures differ from the precomputed source column: Ga/PBE+D3(5), −157.09 K; EGaIn/PBE(6), −155.53 K; EGaIn/PBE+D3(6), −186.31 K. The CSV uses the temperature columns for all 54 rows.

**[Temperature series](temperature-series.csv)** — simulated density (g/cm³) and self-diffusion (10⁻⁴ cm²/s) at eight target temperatures per material and model, including sub-melting points (Figs. 3 and 6). `*_sd_*` gives the corresponding standard deviation. Join the 432 rows to the model comparison on `system` and `model_dir`.

To redraw the [EGaIn figure](egain-tradeoff.png) from the benchmark CSV, run `python3 results/plot_tradeoff.py` from the repository root (requires Matplotlib).
