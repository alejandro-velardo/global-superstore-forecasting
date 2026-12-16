# Generative AI usage log

Mandatory for the report appendix *"Declaration of Generative AI Tool Usage"*. Add an entry **every time**
AI meaningfully shapes code, analysis or text. Be honest about errors — at least one documented
incorrect/suboptimal AI output (and how you caught it) is **required**.

| # | Date | Member | Tool | Scope | Prompt (short) | What we kept / changed | AI error? How detected & fixed |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-12 | Alejandro | Claude (Cowork) | Repo scaffolding | "Create an initial repo for the Global Superstore project from the assignment PDF" | Repo structure, `src/superstore` modules, tests, report skeleton. Reviewed by: _TBD_ | Yes — first date parser used `format="mixed"`, which silently swapped day/month on some US-style rows (`11/8/2016` → 11 Aug). Caught by unit test `test_parse_dates_detects_monthfirst`; fixed by inferring a single format per column. |
| 2 | 2026-12-08 | Alejandro | Claude Code | Theory explanation, project planning | Project status and what is missing; basics of time series (lags, leakage, temporal split, MAE/RMSE/MAPE) explained step by step | Concepts used to write the notebook and the personal study notes (`docs/notas_q4_alejandro.md`). Alejandro wrote the code and ran it; the AI gave hints and short snippets, not whole notebooks. | No |
| 3 | 2026-12-08 | Alejandro | Claude Code | Bug fixing, seasonality share by market (section 2.2) | "I wrote `groupby(["market","year"])["sales"].transform("sum")`, is it wrong?" | Fixed the aggregation so that each market has one row per month. Kept the check "shares of a market-year add up to 1". | Yes — the AI first hinted that the `transform("sum")` line was the problem. It was not: the line was correct. The real cause was one cell earlier, where `by_market` was grouped by market × category × month, so each share was one category's share and the yearly profile summed to about 1/3. Detected because Alejandro asked whether his line was wrong, the AI inspected the notebook, and the sum check gave 0.33 instead of 1. |
| 4 | 2026-12-08 | Alejandro | Claude Code | Code guidance and writing (sections 3.1-3.7: seasonal naive, trend + month regression, gradient boosting, Holt-Winters) | Step-by-step guidance on each model; interpretation of the results asked to the AI to save time | Alejandro wrote and ran the code. The written conclusions after each result were drafted by the AI from the real outputs. [TODO: Alejandro to confirm which texts he rewrote.] Settings chosen on 2013, test 2014 used once. | No |
| 5 | 2026-12-08 | Alejandro | Claude Code | Refactoring, notebook order and Holt-Winters check | Reorder section 3 so it runs top to bottom; add the additive Holt-Winters check on 2014 | Reordered sections, separated the gradient boosting and regression conclusions, added the additive Holt-Winters cell so the 9.6% cited in the text is backed by the notebook. | Yes — in the first attempt the AI left duplicated lines in the test cell, which raised `NameError: name 'test_results' is not defined`. Detected by running the whole notebook from scratch with `jupyter nbconvert --execute`; fixed and re-run until it passed. |
| 6 | 2026-12-13 | Alejandro | Claude Code | Code generation, profit forecast (A6, section 4) | "Hazmelo tú" (asked the AI to write it, exception to the usual guided mode) | Section 4 written by the AI with the same method as sales: tuning on 2013, test on 2014 used once, plus the sales forecast × average margin model. [TODO: Alejandro to review and be able to explain it.] | [TODO: add any error found when reviewing] |
| 7 | [TODO date] | Alejandro | Claude Code | Code and writing, forecast by category (A8, section 5) | [TODO] | [TODO: who wrote which part] | [TODO] |

## Scope categories
code generation · refactoring · bug fixing · visualisation ideas · theory explanation · writing/editing · literature

## Verification checklist for AI-generated code
- [ ] We understand every line and could re-derive it
- [ ] Unit test or manual check on a known case
- [ ] No data leakage (temporal order respected)
- [ ] Vectorised (no row-wise loops)
