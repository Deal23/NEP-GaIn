# Results and source data

[**High-resolution figure gallery**](figures/README.md) · [Model benchmarks (CSV)](benchmarks.csv) · [Paper](https://doi.org/10.1002/mgea.70091)

| Scientific question | Open the data | Paper |
| :-- | :-- | :-- |
| Where do solid and liquid coexist? | [Three interface descriptors](figures/fig8-interface-comparison.png) · [Local Lindemann map and histogram](figures/fig8b-lindemann.png) | Fig. 8b–f |
| Which potential reproduces melting? | [54 model–material comparisons](benchmarks.csv), including melting temperatures and experimental references | Fig. 9, Table S4 |
| How do density and diffusion change with temperature? | [432 temperature points](temperature-series.csv) | Figs. 3 and 6 |
| How well is local liquid structure reproduced? | [54 first RDF peaks](rdf-first-peaks.csv), with positions, heights and references | Fig. 10 benchmark |
| How does the DFT functional affect model choice? | [Full-resolution radar plot](figures/original/Fig-10.png?raw=true) · [Median errors by functional and material](functional-summary.csv) | Fig. 10; medians from the model CSV |

## Identify the phases, then measure the melting point

In the prepared EGaIn cell, bond-orientational order ($q_4$, $q_6$, $q_8$) gives overlapping distributions in the two phases (Fig. 8d–f). The two peaks in per-atom potential energy mainly reflect Ga and In (Fig. 8c; Fig. S6). The local Lindemann parameter $L_i$ instead averages the relative fluctuations in each atom’s neighbour distances (Eq. 3). Its two peaks correspond to spatially distinct low- and high-mobility regions (Fig. 8b). The melting temperatures in Fig. 9 are measured in separate equilibrated coexistence runs.

[![EGaIn atoms coloured by local Lindemann parameter, alongside its bimodal distribution. The dashed line marks the mean.](figures/fig8b-lindemann.png)](figures/original/Fig-8.png?raw=true)

*Figure credits:* Chen Hua & Jing Liu, [*Machine Learning Potential for Ga–In Alloy Melting*](https://doi.org/10.1002/mgea.70091) (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [interface comparison](figures/fig8-interface-comparison.png) uses maps from the [author’s Fig. 8 PNG](figures/original/Fig-8.png?raw=true), in the order e, c, b. Their colour scales are unchanged. The map and histogram above are a native-resolution crop of panel b. The [radar preview](figures/fig10-benchmark-radar.jpg) is reduced from the [author’s Fig. 10 PNG](figures/original/Fig-10.png?raw=true).

## Melting: closest of 18 for each material

| Material | Potential | Simulated, mean ± SD (K) | Experiment (K) | Simulated − experiment (K) |
| :-- | :-- | --: | --: | --: |
| Ga | [LDA(3)](../NEP_train/2_nep_txt/lda-EF-1-2/nep.txt) | 305.00 ± 1.97 | 303 | +2.00 |
| In | [PBE+D3(3)](../NEP_train/2_nep_txt/pbe+d3-EF-1-2/nep.txt) | 421.38 ± 2.53 | 430 | −8.62 |
| EGaIn | [LDA(2)](../NEP_train/2_nep_txt/lda-EF-1-1/nep.txt) | 286.54 ± 1.35 | 288.85 | −2.31 |

Each row selects the smallest absolute deviation for that material. Mean and SD describe the final 100 ps of coexistence. The [near-eutectic cell](../GPUMD/2_Tm/mp-EGaIn/model.xyz) contains 15,552 Ga and 2,916 In atoms.

## Model families: the answer depends on the property

The [full-resolution radar](figures/original/Fig-10.png?raw=true) has one panel per DFT functional and one curve per set of energy/force/virial weights. Its 12 axes pair three materials with four properties. The rim is 0% absolute percentage error; the labelled inner rings mark 20% and 50%.

The table below uses the [repository CSV](benchmarks.csv), including the temperature-based melting errors defined below. Each cell identifies the family with the **lowest median error** across the same [six weight settings](../NEP_train/README.md). The [nine-row summary](functional-summary.csv) gives all three families.

| Material | Melting | Density | First RDF peak position | Self-diffusion |
| :-- | :-- | :-- | :-- | :-- |
| Ga | LDA · 14.67% | PBE+D3 · 0.74% | PBE · 0.29% | PBE+D3 · 10.06% |
| In | PBE+D3 · 6.01% | LDA · 2.08% | PBE+D3 · 0.16% | PBE+D3 · 6.33% |
| EGaIn | LDA · 8.99% | PBE+D3 · 0.40% | PBE · 2.90% | PBE+D3 · 9.78% |

### Units and comparisons

Join the model-level CSVs by `system` and `model_dir`. `paper_model` is the label in the article; `model_dir` locates the corresponding [potential](../NEP_train/2_nep_txt/).

- **Melting:** `tm_K`, `tm_sd_K` and `tm_ref_K` are the simulated mean, trajectory SD and experimental reference (K). `tm_error_pct = 100 × abs(tm_K − tm_ref_K) / tm_ref_K`. Three signed differences from the temperature columns differ from the precomputed source column: Ga/PBE+D3(5), −157.09 K; EGaIn/PBE(6), −155.53 K; EGaIn/PBE+D3(6), −186.31 K.
- **Density and diffusion:** the temperature series gives means and SDs at eight target temperatures per model and material, in g/cm³ and 10⁻⁴ cm²/s. Density errors use the nearest reference within 5 K; the EGaIn reference uses 6.24 g/cm³ at 293 K and a [published temperature slope](https://doi.org/10.3139/146.111151). Diffusion errors use linear interpolation within the reference range: experiment for Ga and In, [previous simulation](https://doi.org/10.1088/1674-1056/adc661) for EGaIn. Both errors are averaged over matched temperatures.
- **Liquid structure:** the first-peak table gives the simulation target temperatures (Ga 323 K, In 773 K, EGaIn 433 K). `r_peak_A`, `r_ref_A` and the signed shift `delta_r_A` are in Å; `g_peak` and `g_ref` are dimensionless heights. The Fig. 10 comparison uses `100 × abs(delta_r_A) / r_ref_A` with peak positions fitted to the reference curves. Positions and shifts are rounded separately.

**Rebuild from the repository root** (Python, Matplotlib and Pillow):

```sh
python3 results/build_overview.py   # native artwork → previews; benchmark CSV → melting overview and medians
python3 results/plot_tradeoff.py    # benchmark CSV → EGaIn density–melting plot
```

Open the [melting overview](figures/overview.png?raw=true) or the [EGaIn melting–density plot](egain-tradeoff.png?raw=true) at full resolution.
