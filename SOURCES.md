# Source notes

The 2025 team archive is maintained by CYZ Chan. Links below point to [revision `5b23eb6`](https://github.com/cyzChen1362/CUMCM2025C/tree/5b23eb689001c238aa0ea21f9035943fdc10c719) so the inputs to these figures remain identifiable.

| Companion artifact | Source and scope |
| :--- | :--- |
| [Model coefficients](model.py) | [The nine MATLAB coefficients](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Code_FromMATLAB/segmented_nonlinear_model_dual_pdp.m#L7-L15) and [the equation](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Code_FromMATLAB/segmented_nonlinear_model_dual_pdp.m#L186-L213). |
| [Curve samples](results/curves.csv) | New evaluations of that equation at quarter-week intervals over weeks 12–30, for three illustrative fixed BMI values. Multiplying by 100 converts the fraction to a percentage. |
| [Cover graphic](figures/cover.svg) | A stylized crop of the same model over 24 equally spaced BMI values from 18 to 35. Use the [labeled chart](figures/curves.svg) to read values. |
| [Spearman coefficients](results/correlations.csv) | The three off-diagonal pairs from the team's [stored matrix](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1/spearman_corr_matrix.csv), exported to eight decimal places. |

## The change in slope

With gestational week `w`, BMI `b` and `h = max(0, w − 20)`, the term order is

```text
1, w, b, h, w², b², h², w·b, h·b
```

The terms involving the hinge vanish at week 20, so the fitted value stays continuous there. The slope to the right minus the slope to the left is `0.029171 − 0.000414·b` in fraction units per week. [Tests](test_model.py) check this derivative against finite differences and compare the curve samples to the original expression.

## Rank analysis

The [competition script](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_1/Spearman.py) used a preprocessed workbook. [ranks.py](ranks.py) implements the same rank statistic for a local UTF-8 CSV, using average ranks for ties and dropping incomplete triples. It prints only the sample count and the three coefficients. It does not calculate p-values.

```sh
python3 ranks.py local/input.csv
```

Use headers `week,bmi,y_fraction` or `检测孕周,孕妇BMI,Y染色体浓度`. This optional step requires a separate, authorized local input. The plotted grid contains fitted values and cannot reproduce the sample correlations. No individual records are included here.

## Timing example

We selected two rows of Group1 from [the team's threshold scan](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_2/risk_by_week_all_groups.csv#L652-L702), lines 652 and 702, after the contest. The rows retain records at or beyond each threshold. The second set is a subset of the first. The counts of “yes” labels are recoverable from `n × p_hat`.

| Threshold | Yes / retained | Raw score | Conservative score |
| :--- | :--- | ---: | ---: |
| 24 | 31 / 32 | 0.227138 | 0.315475 |
| 25 | 9 / 9 | 0.221053 | 0.430460 |

[The original script](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/Original_Code/Question_2/Risk_Function.py) minimizes `0.7 × (1 − p) + 0.3 × (week − 11) / 19`. The raw version uses the observed fraction. The conservative version uses the lower endpoint of the Wilson interval (z = 1.96). The “yes” label comes from the team's input table. These scores describe a contest objective. They do not quantify individual risk. The calculation treats records as independent for the interval and does not adjust for possible repeated measurements.

[The regression tests](test_risk.py) compare the calculation to both saved scores and both lower bounds to 12 decimal places. [Run the example](risk.py) with `python3 risk.py` to rebuild the figure from aggregate counts.

## Scope

The independent Python implementation, tests and artwork in this repository were prepared after the contest. The award belongs to the team’s original submission. See [the team record](https://github.com/cyzChen1362/CUMCM2025C/blob/5b23eb689001c238aa0ea21f9035943fdc10c719/README.md#L45-L94) for the division of work. The original Python and MATLAB scripts for all four problems retain their own data, path and software requirements.
