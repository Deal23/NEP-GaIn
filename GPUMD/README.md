# GPUMD simulation inputs

| Inputs | Use |
| :-- | :-- |
| [Initial structures](0-Sample_initial_xyz/) | Elemental and alloy structures, MD and Monte Carlo inputs, and the [NEP89](https://doi.org/10.1038/s43588-026-01009-6) sampling potential. Pair the matching `model.xyz`, `run.in` and sampling potential in a working directory. |
| [Thermophysical properties](1_basic_prop/) | Temperature sweeps for [Ga](1_basic_prop/mp-142/), [In](1_basic_prop/mp-85/) and [EGaIn](1_basic_prop/mp-1184904-EGaIn/): density from thermodynamic output, liquid structure from radial distribution functions and self-diffusion from mean-square displacements. The inputs also record bond-orientational order (`q4`, `q6`, `q8`). |
| [Melting](2_Tm/) | Two-phase coexistence inputs for [Ga](2_Tm/mp-142/), [In](2_Tm/mp-85/) and [EGaIn](2_Tm/mp-EGaIn/), including [EGaIn cell construction](2_Tm/mp-EGaIn/Construction/). |

## Run the EGaIn density example

This 25,904-atom temperature sweep uses [PBE+D3(4)](../NEP_train/2_nep_txt/pbe+d3-EF-1-10/). From the repository root, with GPUMD 4.8 on your `PATH` and a compatible GPU:

```sh
work=$(mktemp -d "${TMPDIR:-/tmp}/nep-gain.XXXXXX")
inputs=GPUMD/1_basic_prop/mp-1184904-EGaIn
cp "$inputs/model.xyz" "$inputs/run.in" "$work/"
cp NEP_train/2_nep_txt/pbe+d3-EF-1-10/nep.txt "$work/nep.txt"
printf 'Run directory: %s\n' "$work"
(cd "$work" && gpumd)
```

The run writes `thermo.out`, `rdf.out` and `msd.out` to `$work`. The [temperature series](../results/temperature-series.csv) contains the tabulated density and diffusion results.

For melting runs, use the group-labelled structure and select the cell size, initial temperature, hot/cold window and run length for the chosen potential. Confirm a persistent solid–liquid interface before averaging the coexistence temperature.
