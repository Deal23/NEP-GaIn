# NEP-GaIn · 镓铟合金的熔化

本仓库提供纯镓、纯铟和共晶镓铟（EGaIn）的训练数据、势文件和物性基准。论文从原子运动识别固液界面，再比较不同势对熔点、液态结构和输运的预测。

[论文全文（PDF）](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [基准数据](results/) · [高清图集](results/figures/README.md) · [BibTeX](CITATION.bib) · [English](README.md)

## 识别固液界面

EGaIn 在室温附近熔化。在制备的两相构型中，固液两相的键取向序参数（$q_4$、$q_6$、$q_8$）分布重叠。单原子势能主要反映 Ga 与 In 的元素差异。

**局域运动可以区分两相。** 局域 Lindemann 参数 $L_i$ 衡量近邻间距的相对波动。低活动性与高活动性的原子各自聚集成区，显示出固液界面。确认两相持续共存后，以稳定的体系温度估计熔点。

[![同一 EGaIn 构型按键取向序、单原子势能和局域 Lindemann 参数分别着色。局域运动图显示出固液界面。](results/figures/fig8-interface-preview.webp)](results/figures/original/Fig-8.png?raw=true)

*图 8｜从左至右为 e、c、b 三个子图的原子分布。完整原图还给出了相应的直方图。* [高清原图 · 7,408 × 5,528](results/figures/original/Fig-8.png?raw=true)

## 按目标物性选势

我们分别用 LDA、PBE 和 PBE+D3 标注同一批 **1,920 个构型**。每套数据采用六组训练权重，共得到 **18 个神经演化势（NEP）**。下表列出各材料中熔点最接近实验的模型：

| 材料 | 对应模型 | 预测熔点（K） | 实验熔点（K） |
| :-- | :-- | --: | --: |
| Ga | [LDA(3)](NEP_train/2_nep_txt/lda-EF-1-2/) | 305.00 | 303 |
| In | [PBE+D3(3)](NEP_train/2_nep_txt/pbe+d3-EF-1-2/) | 421.38 | 430 |
| EGaIn | [LDA(2)](NEP_train/2_nep_txt/lda-EF-1-1/) | 286.54 | 288.85 |

对自扩散系数，PBE+D3 在三种材料中的[误差中位数](results/functional-summary.csv)均最低（每种泛函六组权重）。雷达图同时比较熔点、密度、径向分布函数第一峰位置和自扩散系数。

[![LDA、PBE 和 PBE+D3 各对应一幅雷达图。12 个轴覆盖三种材料和四项物性。](results/figures/fig10-benchmark-radar.jpg)](results/figures/original/Fig-10.png?raw=true)

*图 10｜每条曲线代表一组能量、力和维里权重。越靠近外圈（0% 误差），预测越接近参考值。* [高清原图 · 7,405 × 2,650](results/figures/original/Fig-10.png?raw=true)

## 项目组成

| 目录 | 数据入口 |
| :-- | :-- |
| [`results/`](results/) | [54 组「势 × 材料」对比](results/benchmarks.csv) · [密度与自扩散温度序列](results/temperature-series.csv) · [径向分布函数第一峰](results/rdf-first-peaks.csv) |
| [`NEP_train/`](NEP_train/) | [DFT 标注的训练构型](NEP_train/1_train_xyz/) · [训练好的 GPUMD 势文件](NEP_train/2_nep_txt/) |
| [`GPUMD/`](GPUMD/) | [采样初始结构](GPUMD/0-Sample_initial_xyz/) · [物性计算输入](GPUMD/1_basic_prop/) · [两相熔点模拟输入](GPUMD/2_Tm/) |

## 论文信息

Chen Hua & Jing Liu. **Machine Learning Potential for Ga–In Alloy Melting**. *Materials Genome Engineering Advances* **4**(3), e70091 (2026).

[DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [论文许可](https://creativecommons.org/licenses/by/4.0/)
