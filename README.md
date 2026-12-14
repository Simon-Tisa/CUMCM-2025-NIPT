<img src="figures/cover.svg" width="100%" alt="CUMCM 2025 · Problem C · NIPT timing and risk · National First Prize · Zhongguo Cai and team">

[中文说明](README_zh.md) · [Model code](model.py) · [Figure data](results/curves.csv) · [Team archive](https://github.com/cyzChen1362/CUMCM2025C) · [Sources](SOURCES.md)

## How much does a single correlation hide?

Our three-person team received a **National First Prize** in the 2025 China Undergraduate Mathematical Contest in Modeling for our work on non-invasive prenatal testing (NIPT).

I’m **Zhongguo Cai**. I led the team and was responsible for Problem 1, from model formulation and implementation to experiments and writing. I also worked with CYZ Chan on the models for Problems 2 and 4 and on the implementation of Problem 2.

This is my independently maintained companion to our [original team project](https://github.com/cyzChen1362/CUMCM2025C). I rewrote the first problem’s analysis tools in Python so readers can explore the fitted model without the underlying records.

## Problem 1 · A closer look at the fit

In our [rank correlation table](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1/spearman_corr_matrix.csv), the Y-chromosome fraction had a weak positive association with gestational week (Spearman ρ = **+0.097**) and a weak negative association with BMI (**−0.136**). A single rank correlation summarizes a monotonic relationship. It can miss changes in slope.

<img src="figures/curves.svg" width="100%" alt="Fitted Y-chromosome fraction by gestational week for three BMI values. The slope changes at the model’s fixed week-20 knot.">

**Why the bend at week 20?** Our piecewise model includes a hinge term, `h = max(0, week − 20)`. This fixes the location of the bend. The interaction between the hinge and BMI lets the change in slope vary across curves.

The lines show the archived equation evaluated at three fixed BMI values. The knot is a modeling choice. These curves do not establish a clinical cutoff or recommend a testing week.

## Explore the four problems

| Problem | Modeling approach | Original work |
| :--- | :--- | :--- |
| 1 · Y-chromosome fraction | Rank correlations, nonlinear terms and interactions | [Analysis](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1) · [MATLAB equation](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Code_FromMATLAB/segmented_nonlinear_model_dual_pdp.m#L7-L15) |
| 2 · Timing by BMI group | Simulation and risk comparisons across candidate groupings | [Code](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_2) |
| 3 · Multiple sources of uncertainty | Combine the probability of detection with a measure of GC-content reliability | [Code](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_3) |
| 4 · Abnormality classification | Feature selection, resampling and logistic regression | [Code](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_4) |

## Run the figures locally

The companion uses the Python standard library. Tested with Python 3.9 and 3.12.

```sh
git clone https://github.com/Simon-Tisa/CUMCM-2025-NIPT.git
cd CUMCM-2025-NIPT
python3 build.py
python3 -m unittest -v
```

The build draws both SVGs and exports [219 fitted values](results/curves.csv) and [three archived correlations](results/correlations.csv). It evaluates the saved coefficients without refitting the model. The [optional rank analysis](SOURCES.md#rank-analysis) needs a local CSV.

## Credits

- **Zhongguo Cai** · Problem 1, joint modeling on Problems 2 and 4, joint implementation and experiments on Problem 2, figures and team coordination.
- **[CYZ Chan](https://github.com/cyzChen1362)** · Problem 3, implementation and experiments for Problem 4, shared work on Problems 2 and 4, figures and maintenance of the original repository.
- **Lsuuu_econ** · Writing for Problems 2–4, figures and manuscript revision.

[Team contribution record](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/README.md#L45-L94) · [Original competition code](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code) · [Preprocessing notebook](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719/NoteBook/Data_Preprocessing)
