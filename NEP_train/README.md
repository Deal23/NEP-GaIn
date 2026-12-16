# Training data and potentials

## Reference configurations

CP2K 2024.1 labels the same **1,920 configurations** with [LDA](1_train_xyz/lda.xyz), [PBE](1_train_xyz/pbe.xyz) and [PBE+D3](1_train_xyz/pbe+d3.xyz). Each file contains 344 pure Ga, 254 pure In and 1,322 alloy frames, with 150–768 atoms per frame. Match the three files by frame index; species and atom order agree.

| Extended XYZ field | Meaning and units |
| :-- | :-- |
| `species`, `pos`, `Lattice` / `lattice` | Element, positions (Å) and periodic cell vectors (Å). |
| `energy`, `force`, `virial` | Total frame energy (eV), atomic forces (eV/Å) and nine frame virial components (eV). |
| `Config_type` | Sampling provenance. Use `species` for composition: the tags reverse the Ga/In fractions in frames 645, 646 and 1,706–1,710 (1-based). |

PBE+D3 uses lowercase `lattice`; its final 120 frames omit `pbc`. The matching PBE frames specify periodicity along all three axes.

Use the distributed energies as supplied. [GaIn.json](0-Energy_shift_base/GaIn.json) records the LDA and PBE reference energies (eV/atom) from [isolated atoms in 20 Å cubic cells](0-Energy_shift_base/). The PBE+D3 energies include the dispersion correction.

## Find a potential

The `model_dir` column in the [benchmark CSV](../results/benchmarks.csv) maps each paper label to a folder under [2_nep_txt/](2_nep_txt/). For example, PBE+D3(4) maps to [pbe+d3-EF-1-10/nep.txt](2_nep_txt/pbe+d3-EF-1-10/nep.txt).

| Index in paper | Directory suffix | Loss weights (energy : force : virial) |
| :-- | :-- | :-- |
| (1) | `EFV` | 1 : 1 : 0.1 |
| (2) | `EF-1-1` | 1 : 1 : 0 |
| (3) | `EF-1-2` | 1 : 2 : 0 |
| (4) | `EF-1-10` | 1 : 10 : 0 |
| (5) | `EF-1-20` | 1 : 20 : 0 |
| (6) | `EF-1-100` | 1 : 100 : 0 |

**Training settings.** GPUMD 4.8, NEP4 (Ga, In), radial/angular cutoffs of 6/5 Å, `n_max 4 4`, `basis_size 8 8`, `l_max 4 2 1`, 60 neurons and `zbl 1.25 2.5 0.7`. Training used a batch size of 400 and a population of 52; the distributed models completed 100,000 generations in total. See the [paper](https://doi.org/10.1002/mgea.70091) for the iterative sampling and training procedure.
