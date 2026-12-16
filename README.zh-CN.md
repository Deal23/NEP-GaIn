# NEP-GaIn · 镓铟合金的熔化

Chen Hua & Jing Liu. **Machine Learning Potential for Ga–In Alloy Melting**. *Materials Genome Engineering Advances* **4**(3), e70091 (2026).

[DOI: 10.1002/mgea.70091](https://doi.org/10.1002/mgea.70091) · [论文全文（PDF）](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091) · [基准数据](results/) · [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [English](README.md)

## 用局域原子运动识别固液界面

共晶镓铟（EGaIn）在室温附近熔化。固液两相的键取向序参数（$q_4$、$q_6$、$q_8$）分布重叠。单原子势能虽有双峰，却主要反映 Ga 与 In 的元素差异。

**我们的局域 Lindemann 参数 $L_i$ 衡量近邻间距的相对波动。** 它的两个峰分别对应空间上分开的类固态区和类液态区，界面由此可见。待界面稳定后，即可从两相共存温度读出熔点。

[![同一共晶镓铟构型的三种着色方式：键取向序参数、单原子势能和局域 Lindemann 参数。局域运动图清晰显示出两个区域。](results/figures/fig8-interface-comparison.png)](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091#page=10)

## 按目标物性选势

三种 DFT 泛函各配六组训练权重，共得到 **18 个神经演化势（NEP）**。

- **熔点：** Ga 和 EGaIn 以 LDA 系列最接近实验，In 则以 PBE+D3 系列最接近。对 EGaIn，LDA(2) 预测 **286.54 K**，实验值为 **288.85 K**。[查看全部 54 组预测](results/figures/overview.png)。
- **自扩散：** 按每种泛函的六组权重比较，PBE+D3 在三种材料中的[误差中位数](results/functional-summary.csv)均最低。

[![论文基准雷达图：LDA、PBE 和 PBE+D3 各一幅。12 个轴对应 Ga、In、EGaIn 的熔点、密度、径向分布函数第一峰位置和自扩散系数。](results/figures/fig10-benchmark-radar.jpg)](results/figures/fig10-benchmark-radar.jpg)

*[图 10](https://journal.hep.com.cn/mgea/EN/PDF/10.1002/mgea.70091#page=12)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。三种材料 × 四项物性：熔点、密度、径向分布函数第一峰位置、自扩散系数。每条曲线对应一组能量、力和维里权重。越靠近外圈（0% 误差），预测越接近参考值。*

## 项目组成

| 目录 | 内容 |
| :-- | :-- |
| [`results/`](results/) | [54 组「势 × 材料」对比](results/benchmarks.csv) · [径向分布函数第一峰](results/rdf-first-peaks.csv) · [密度与自扩散系数随温度的变化](results/temperature-series.csv) |
| [`NEP_train/`](NEP_train/) | 三种泛函标注的[同一批 1,920 个构型](NEP_train/1_train_xyz/) · [18 个训练好的势文件](NEP_train/2_nep_txt/) |
| [`GPUMD/`](GPUMD/) | [采样初始结构](GPUMD/0-Sample_initial_xyz/) · [物性计算输入](GPUMD/1_basic_prop/) · [两相熔点模拟输入](GPUMD/2_Tm/) |
