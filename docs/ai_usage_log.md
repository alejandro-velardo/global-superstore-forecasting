# Generative AI usage log

Mandatory for the report appendix *"Declaration of Generative AI Tool Usage"*. Add an entry **every time**
AI meaningfully shapes code, analysis or text. Be honest about errors — at least one documented
incorrect/suboptimal AI output (and how you caught it) is **required**.

| # | Date | Member | Tool | Scope | Prompt (short) | What we kept / changed | AI error? How detected & fixed |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-12 | Alejandro | Claude (Cowork) | Repo scaffolding | "Create an initial repo for the Global Superstore project from the assignment PDF" | Repo structure, `src/superstore` modules, tests, report skeleton. Reviewed by: _TBD_ | Yes — first date parser used `format="mixed"`, which silently swapped day/month on some US-style rows (`11/8/2016` → 11 Aug). Caught by unit test `test_parse_dates_detects_monthfirst`; fixed by inferring a single format per column. |
| 2 | 2026-12-04 | Mireia | Claude (Claude Code) | Code generation, data preparation | "Create my branch from Paula's cleaning and build the notebook with the exploration I need for the margin model (correlations, discount curve, discount effect by sub-category and season) and the encoding/scaling pipeline" | `notebooks/03_margin_model.ipynb` (sections 1–3) and figures `M_*.png`. Models (section 4) still to be written by me. Reviewed by: Mireia _TBD_ | Yes — the first version used `category` + `sub_category` and `market` + `market_region` together with sales, list price and shipping cost in the linear model. Detected by checking correlations (sales–shipping cost 0.91) and that each sub-category belongs to one category (nested variables, redundant coefficients). Fixed with separate predictor sets for linear and tree-based models. |
| 3 | 2026-12-04 | Mireia | Claude (Claude Code) | Code generation, model evaluation | "Build the margin models (baseline, linear, full linear with interactions, + discount x quarter, random forest tuned with TimeSeriesSplit) in separate blocks, plus a section where the professor can check the prediction for any order line" | `notebooks/03_margin_model.ipynb` sections 4–6 and figures `M_model_comparison.png`, `M_variable_importance.png`. Reviewed by: Mireia _TBD_ | Yes — a first version tested the 16 interaction terms with a text constraint that statsmodels could not parse reliably (term names contain `:` and `[T.`); replaced by an explicit restriction matrix before running. Also: slopes from M3 must be evaluated at a stated discount (here the typical 33%), not at 0, because the model has a discount-squared term. |
| 4 | 2026-12-04 | Mireia | Claude (Claude Code) | Code generation, model evaluation | "Add extra models: gradient boosting and direct loss classifiers" | `notebooks/03_margin_model.ipynb` section 7. Reviewed by: Mireia _TBD_ | Yes — section 6 defined a profitable line as margin > 0, so the 224 lines of 2014 with margin exactly 0 were counted as losses (25.9% instead of 24.6%), while section 7 used margin < 0. Detected when the two tables gave different figures for the same model; fixed by defining a loss as margin < 0 everywhere and updating the conclusions and the report summary. |
| 5 | 2026-12-04 | Mireia | Claude (Claude Code) | Code generation, model evaluation | "Prepare a backup of the forecasting part (Q4) in a separate folder, with the same figure style and a notebook the professor can run" | `notebooks/backup_alejandro/04_sales_forecast.ipynb` and figures `F_monthly_sales.png`, `F_forecast_2014.png`. Provisional; to compare with Alejandro's version. Reviewed by: Mireia _TBD_ | None found in the results so far. Design check: gradient boosting uses only the 12-month lag, because shorter lags would need 2014 sales that are unknown when the whole year is forecast at once (leakage). |
| 6 | | | | | | | |

## Scope categories
code generation · refactoring · bug fixing · visualisation ideas · theory explanation · writing/editing · literature

## Verification checklist for AI-generated code
- [ ] We understand every line and could re-derive it
- [ ] Unit test or manual check on a known case
- [ ] No data leakage (temporal order respected)
- [ ] Vectorised (no row-wise loops)
