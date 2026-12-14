<img src="figures/cover.svg" width="100%" alt="2025 年全国大学生数学建模竞赛 C 题 · 国家一等奖">

[English](README.md) · [模型代码](model.py) · [曲线数据](results/curves.csv) · [原团队仓库](https://github.com/cyzChen1362/CUMCM2025C) · [数据与公式来源](SOURCES.md)

## NIPT 最优检测时点选择与异常判定

我们三人团队凭借本项目获得 **2025 年全国大学生数学建模竞赛国家一等奖**。我是蔡众国，担任队长。这是我独立维护的项目展示仓库，保留了原团队的署名和各题代码入口。我将自己负责的第一题整理成一套可独立运行的 Python 程序，读者可以在没有原始个体记录的情况下复现模型曲线。

## 第一题 · 一个相关系数能解释多少变化？

在比赛的 [Spearman 相关矩阵](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1/spearman_corr_matrix.csv)中，Y 染色体浓度与检测孕周的秩相关系数约为 **+0.097**，与孕妇 BMI 的秩相关系数约为 **−0.136**。两个数值都很小。把 BMI 固定在不同水平后，再沿孕周观察拟合曲线，就能看到单个秩相关系数难以概括的斜率变化。

<img src="figures/curves.svg" width="100%" alt="固定 BMI 为 20、26 和 32 时，分段模型给出的三条拟合曲线">

**为什么三条线都在第 20 周转折？** 原模型引入了分段项 `h = max(0, 孕周 − 20)`，折点位置由公式预先设定。分段项和 BMI 的交互决定了转折前后斜率的变化幅度。该图仅展示模型性质，不能据此推断临床阈值或确定个人检测时间。

## 四题研究内容与原始代码

| 题目 | 思路 | 团队原稿 |
| :--- | :--- | :--- |
| 第一题 · Y 染色体浓度 | 秩相关分析、分段非线性建模及交互项 | [分析脚本](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1) · [模型系数](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Code_FromMATLAB/segmented_nonlinear_model_dual_pdp.m#L7-L15) |
| 第二题 · BMI 分组与检测时点 | 模拟不同分组方案，比较风险函数 | [第二题](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_2) |
| 第三题 · 多因素风险 | 综合检测达标概率与 GC 含量可靠性 | [第三题](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_3) |
| 第四题 · 异常判定 | 特征筛选、组合采样与逻辑回归 | [第四题](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_4) |

## 本地复现

下载本仓库后，在仓库根目录运行以下两条命令。仅使用 Python 标准库，已经在 Python 3.9 和 3.12 下测试。

```sh
python3 build.py
python3 -m unittest -v
```

程序按照比赛存档里的系数绘图，生成 [219 个拟合点](results/curves.csv) 和 [3 个相关系数](results/correlations.csv)。绘图过程不重新拟合模型。若需用自己有权使用的本地数据重算秩相关系数，可参考 [计算说明](SOURCES.md#rank-analysis)。

## 团队分工

- **蔡众国（Simon-Tisa）** 负责第一题建模、编程、实验与写作，参与第二、四题建模和第二题编程与实验，协调整体进度并参与制图和论文完善。
- **[CYZ Chan](https://github.com/cyzChen1362)** 负责第三题建模与实现、第四题实现与实验，参与第二、四题建模、第二题编程与实验及制图，建立并维护团队原仓库。
- **Lsuuu_econ** 负责第二至四题论文写作，参与制图、论文修订与结果展示。

[原始分工记录](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/README.md#L45-L94) · [完整团队代码目录](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code) · [数据预处理笔记](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/NoteBook/Data_Preprocessing)
