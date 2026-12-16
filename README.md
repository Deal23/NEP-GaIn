# NEP-GaIn · Melting in gallium–indium alloys

[Paper (PDF)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [Benchmark data](results/) · [BibTeX](CITATION.bib) · [简体中文](README.zh-CN.md)

## Paper highlights

Eutectic gallium–indium (EGaIn) melts near room temperature. [Our study](https://doi.org/10.1002/mgea.70091) compares **18 neuroevolution potentials (NEPs)** for gallium, indium and EGaIn.

- **Locate the solid–liquid interface.** The two phases in EGaIn can have similar crystal order. Our local Lindemann parameter distinguishes them through fluctuations in neighbour distances. The stable coexistence temperature gives the melting point.
- **Test melting against experiment.** LDA(2) comes closest for EGaIn: **286.54 K** versus **288.85 K** in experiment. LDA(3) comes closest for Ga and PBE+D3(3) for In.
- **Choose a model by property.** We also benchmark density, liquid structure and self-diffusion. Across six weight settings, PBE+D3 has the lowest median self-diffusion error for all three materials.

[![Local atomic motion reveals the EGaIn interface. The melting benchmark compares all 18 potentials with experiment for Ga, In and EGaIn.](results/figures/overview.png)](results/)

## Repository guide

| Directory | What you can use |
| :-- | :-- |
| [`results/`](results/) | [54 model–material comparisons](results/benchmarks.csv) · [First radial distribution peaks](results/rdf-first-peaks.csv) · [Density and diffusion vs. temperature](results/temperature-series.csv) |
| [`NEP_train/`](NEP_train/) | [1,920 shared configurations](NEP_train/1_train_xyz/) labelled with LDA, PBE and PBE+D3. [18 trained potentials](NEP_train/2_nep_txt/) for GPUMD. |
| [`GPUMD/`](GPUMD/) | [Starting structures](GPUMD/0-Sample_initial_xyz/), [property calculations](GPUMD/1_basic_prop/) and [two-phase melting inputs](GPUMD/2_Tm/). |

## Cite the paper

If you use the method, potentials or benchmark data, please cite:

Chen Hua and Jing Liu. *Machine Learning Potential for Ga–In Alloy Melting*. **Materials Genome Engineering Advances** 4(3), e70091 (2026). [DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff)
