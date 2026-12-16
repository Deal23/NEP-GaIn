# NEP-GaIn · Melting in gallium–indium alloys

[Paper (PDF)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [Results & data](results/) · [Trained models](NEP_train/2_nep_txt/) · [GPUMD inputs](GPUMD/) · [简体中文](README.zh-CN.md)

Crystal order alone can obscure the solid–liquid boundary in eutectic Ga–In (EGaIn). Our local Lindemann parameter locates the interface from fluctuations in neighbour distances. Once the interface stabilizes, the coexistence temperature gives the melting point.

[![Left: local atomic mobility distinguishes solid-like and liquid-like regions in EGaIn. Right: melting-point deviations for all 18 potentials in Ga, In and EGaIn.](results/figures/overview.png)](results/)

We trained **18 neuroevolution potentials** on [1,920 configurations](NEP_train/) labelled with LDA, PBE and PBE+D3, then tested melting, density, liquid structure and self-diffusion. LDA models give the closest melting points for Ga and EGaIn; a PBE+D3 model comes closest for In. For self-diffusion, PBE+D3 has the [lowest median error](results/functional-summary.csv) across six weight settings in all three systems.

Chen Hua & Jing Liu, [*Machine Learning Potential for Ga–In Alloy Melting*](https://doi.org/10.1002/mgea.70091), *Materials Genome Engineering Advances* **4**, e70091 (2026). [Cite](CITATION.cff)
