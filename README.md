# NEP-GaIn · Melting in gallium–indium alloys

Data, trained potentials and GPUMD inputs for gallium, indium and their eutectic alloy (EGaIn). We identify solid–liquid coexistence from atomic motion and test how well each potential predicts melting and transport.

[Paper (PDF)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [Benchmark tables](results/) · [Figure gallery](results/figures/README.md) · [BibTeX](CITATION.bib) · [简体中文](README.zh-CN.md)

## Identifying the solid–liquid interface

EGaIn melts near room temperature. In a prepared two-phase cell, bond-orientational order ($q_4$, $q_6$, $q_8$) overlaps between solid and liquid. Per-atom potential energy mainly distinguishes Ga from In.

**Local motion separates the phases.** The local Lindemann parameter $L_i$ measures relative fluctuations in neighbour distances. Low- and high-mobility atoms occupy distinct regions. Once the interface stabilizes, we read the melting point from the temperature plateau.

[![The same EGaIn cell coloured by bond order, per-atom energy and local Lindemann parameter. The mobility map resolves the interface.](results/figures/fig8-interface-preview.webp)](results/figures/original/Fig-8.png?raw=true)

*Fig. 8 · Atomic maps from panels e, c and b. The full figure includes the corresponding distributions.* [Original PNG · 7,408 × 5,528](results/figures/original/Fig-8.png?raw=true)

## Selecting a potential

We label the same **1,920 configurations** with LDA, PBE and PBE+D3. Six training-weight settings per dataset give **18 neuroevolution potentials**. The closest melting prediction depends on the material:

| Material | Closest model | Simulated melting point (K) | Experiment (K) |
| :-- | :-- | --: | --: |
| Ga | [LDA(3)](NEP_train/2_nep_txt/lda-EF-1-2/) | 305.00 | 303 |
| In | [PBE+D3(3)](NEP_train/2_nep_txt/pbe+d3-EF-1-2/) | 421.38 | 430 |
| EGaIn | [LDA(2)](NEP_train/2_nep_txt/lda-EF-1-1/) | 286.54 | 288.85 |

For self-diffusion, PBE+D3 has the [lowest median error](results/functional-summary.csv) across the six settings in each material. The radar compares melting, density, first radial distribution peak position and self-diffusion.

[![Three radar panels for LDA, PBE and PBE+D3. The 12 axes pair three materials with four properties.](results/figures/fig10-benchmark-radar.jpg)](results/figures/original/Fig-10.png?raw=true)

*Fig. 10 · Each curve is one energy/force/virial weight setting. The outer ring is 0% error.* [Original PNG · 7,405 × 2,650](results/figures/original/Fig-10.png?raw=true)

## Repository guide

| Directory | Start here |
| :-- | :-- |
| [`results/`](results/) | [All 54 model–material comparisons](results/benchmarks.csv) · [Density and diffusion vs. temperature](results/temperature-series.csv) · [RDF peaks](results/rdf-first-peaks.csv) |
| [`NEP_train/`](NEP_train/) | [DFT-labelled configurations](NEP_train/1_train_xyz/) · [Trained GPUMD potentials](NEP_train/2_nep_txt/) |
| [`GPUMD/`](GPUMD/) | [Starting structures](GPUMD/0-Sample_initial_xyz/) · [Thermophysical property inputs](GPUMD/1_basic_prop/) · [Two-phase melting inputs](GPUMD/2_Tm/) |

## Publication

Chen Hua & Jing Liu. **Machine Learning Potential for Ga–In Alloy Melting**. *Materials Genome Engineering Advances* **4**(3), e70091 (2026).

[DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [Article license](https://creativecommons.org/licenses/by/4.0/)
