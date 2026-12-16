# Figures and tables for the report (Q3 margin model, Q4 forecast)

All files are produced by the notebooks (run them again and they are overwritten). Style: `src/superstore/viz/report_style.py`
(one colour per role: blue = model/variable discussed, coral = highlighted result, grey = baseline, dark = real data).

## How to use them in Overleaf

1. Upload the `.png` files to the `figures/` folder of the Overleaf project and the `.tex` files to a `tables/` folder.
2. Figure: `\begin{figure}[htbp]\centering\includegraphics[width=0.85\linewidth]{figures/M_model_comparison.png}\caption{...}\label{fig:m_model_comparison}\end{figure}`
3. Table: `\input{tables/T_M_model_results}` (caption and label are already inside; needs `\usepackage{booktabs}`).

## Q3 — Margin model (`notebooks/03_margin_model.ipynb`)

**Avoid repeating the EDA in the report.** Three figures of section 2 recompute EDA results on the training years only (needed
so that the model decisions do not use 2014). In the report, show the EDA figure and cite it from the model section; keep the
`M_` version for the notebook (or an appendix):

| Model decision | Show in the report | Not repeated in the report |
|---|---|---|
| Predictors of the linear models | J3 `correlation_matrix.png` (Judith) | `M_correlations.png` |
| Discount squared | P1 `margin_vs_discount.png` (Paula) | `M_margin_vs_discount.png` |
| Discount × sub-category interaction | P2 `slope_by_subcategory.png` (Paula) | `M_slope_by_subcategory.png` |

Other EDA results used in the text of the model section:
J2/J4 (Tables and EMEA, compared with the variable importance) and P4 (discounts do not sell more units, used in the
conclusion for the client).


| File | What it shows | Notebook section |
|---|---|---|
| `figures/M_correlations.png` | Pearson correlations (same method as the EDA, J3), 2011–2013 (only the discount is strongly related to the margin) | 2.1 |
| `figures/M_margin_vs_discount.png` | Mean margin per line by discount level; losses from about 30% | 2.2 |
| `figures/M_slope_by_subcategory.png` | Discount slope by sub-category with 95% CI (discount × sub-category interaction) | 2.3 |
| `tables/T_M_preprocessing.tex` | Encoding and scaling of each group of variables | 3.3 |
| `tables/T_M_rf_tuning.tex` | Random forest tuning with time-series cross-validation | 4.3 |
| `figures/M_model_comparison.png` | RMSE on 2014 of M1–M3 | 4.4 |
| `figures/M_variable_importance.png` | Permutation importance (random forest) | 5 |
| `figures/M_loss_matrix.png` | 2×2 table: will the line lose money? (M2, linear model, 2014) | 6 |
| `tables/T_M_model_results.tex` | RMSE, MAE and R² of M1–M3 | 4.4 |
| `tables/T_M_loss_classification.tex` | Loss yes/no: M2, M3 and the logistic regression M4 (correct, losses detected, false alarms, ROC AUC) | 7 |

## Q4 — Sales forecast (`notebooks/04_sales_forecast.ipynb`)

| File | What it shows | Notebook section |
|---|---|---|
| `figures/F_forecast_2014_alejandro.png` | Monthly sales forecasts vs actual sales of 2014 | 3.7 |
| `figures/F_profit_forecast_2014_alejandro.png` | Monthly profit forecasts vs actual profit of 2014 | 4.3 |
