# NEP-GaIn · Melting in gallium–indium alloys

[Read the paper (PDF)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [Benchmark data (CSV)](results/benchmarks.csv) · [Trained potentials](NEP_train/2_nep_txt/) · [简体中文](README.zh-CN.md)

We compare **18 neuroevolution potentials** for gallium, indium and eutectic Ga–In (EGaIn) on four properties: melting temperature, density, the first peak position of the radial distribution function, and self-diffusion. In two-phase simulations, we track the solid–liquid interface with a local Lindemann parameter.

[![Melting temperature versus mean absolute percentage error in density for 18 EGaIn potentials. The dashed line marks the experimental melting point at 288.85 K.](results/egain-tradeoff.png)](results/)

**EGaIn:** [LDA(2)](NEP_train/2_nep_txt/lda-EF-1-1/) gives the closest melting point to experiment (**286.54 K** vs. **288.85 K**). [PBE+D3(4)](NEP_train/2_nep_txt/pbe+d3-EF-1-10/) gives the lowest mean absolute percentage error in density (**0.09%**) and a melting point of **147.37 K**.

## Explore the data

| Start here | What you get |
| :-- | :-- |
| [Benchmark results](results/) | All 54 model–material comparisons, plus [density and diffusion versus temperature](results/temperature-series.csv). |
| [Training data and model guide](NEP_train/) | 1,920 configurations labelled with LDA, PBE and PBE+D3; six loss-weight settings per functional. |
| [GPUMD inputs and run example](GPUMD/) | Initial structures and inputs for sampling, liquid properties and two-phase melting. |

**Cite this work:** Chen Hua & Jing Liu, [*Machine Learning Potential for Ga–In Alloy Melting*](https://doi.org/10.1002/mgea.70091), *Materials Genome Engineering Advances* **4**, e70091 (2026). [Citation metadata](CITATION.cff) · [License](LICENSE)
