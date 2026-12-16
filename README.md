# NEP-GaIn · Melting in gallium–indium alloys

Chen Hua & Jing Liu. **Machine Learning Potential for Ga–In Alloy Melting**. *Materials Genome Engineering Advances* **4**(3), e70091 (2026).

[DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [Full text (PDF)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [Benchmark data](results/) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [简体中文](README.zh-CN.md)

## Seeing the solid–liquid interface

Eutectic Ga–In (EGaIn) melts near room temperature. Its solid and liquid regions overlap in bond-orientational order ($q_4$, $q_6$, $q_8$). The two peaks in per-atom potential energy mainly reflect the difference between Ga and In.

**Our local Lindemann parameter $L_i$ measures relative fluctuations in neighbour distances.** Its two peaks map to distinct solid-like and liquid-like regions, revealing the interface. Once the interface stabilizes, the coexistence temperature gives the melting point.

[![The same prepared EGaIn interface coloured by bond order, per-atom energy and local Lindemann parameter. Only the mobility map clearly separates the two regions.](results/figures/fig8-interface-comparison.png)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091#page=10)

## Choosing a potential by property

We compare **18 neuroevolution potentials**: three DFT functionals, six loss-weight settings each.

- **Melting:** LDA comes closest to experiment for Ga and EGaIn; PBE+D3 comes closest for In. For EGaIn, LDA(2) predicts **286.54 K** versus **288.85 K** in experiment. [All 54 predictions](results/figures/overview.png).
- **Self-diffusion:** PBE+D3 has the [lowest median error](results/functional-summary.csv) across the six settings in all three materials.

[![Published radar benchmark for LDA, PBE and PBE+D3. The 12 axes compare melting, density, first RDF peak position and self-diffusion for Ga, In and EGaIn.](results/figures/fig10-benchmark-radar.jpg)](results/figures/fig10-benchmark-radar.jpg)

*[Fig. 10](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091#page=12) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Three materials × four properties: melting, density, first RDF peak position and self-diffusion. Each curve is one set of energy/force/virial weights. Lower errors lie closer to the outer ring (0%).*

## Repository guide

| Directory | Contents |
| :-- | :-- |
| [`results/`](results/) | [54 model–material comparisons](results/benchmarks.csv) · [First RDF peaks](results/rdf-first-peaks.csv) · [Density and diffusion vs. temperature](results/temperature-series.csv) |
| [`NEP_train/`](NEP_train/) | [1,920 configurations](NEP_train/1_train_xyz/) labelled with LDA, PBE and PBE+D3 · [18 trained potentials](NEP_train/2_nep_txt/) |
| [`GPUMD/`](GPUMD/) | [Starting structures](GPUMD/0-Sample_initial_xyz/) · [Thermophysical property inputs](GPUMD/1_basic_prop/) · [Two-phase melting inputs](GPUMD/2_Tm/) |
