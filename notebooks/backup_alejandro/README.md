# Backup of the forecasting part (Q4)

Provisional version of the monthly sales forecast, prepared on Mireia's branch so that the forecasting part of the
project is covered. It will be compared with Alejandro's version when it is ready; only one version goes into the
final report.

## How to run

1. From the project root: `pip install -r requirements.txt` and place `Global_Superstore2.csv` in `data/raw/`.
2. Open `04_sales_forecast.ipynb` and run all cells (less than 1 minute).

## Contents

| Section | What it does | Report section |
|---|---|---|
| 1 | Loads the data with the shared cleaning and adds up the sales of each month | 3 |
| 2 | Monthly sales by year: trend and seasonality (figure `F_monthly_sales.png`) | 3 |
| 3 | Temporal split (2011–2013 / 2014), encoding and scaling | 2, 5 |
| 4 | Models: seasonal naive (baseline), trend + month regression, gradient boosting with lags | 4, 5 |
| 5 | Results on 2014 (figure `F_forecast_2014.png`) and limitations | 5 |

It reuses the project code in `src/superstore` (`aggregate_panel`, `add_calendar_features`, `add_lag_features`,
evaluation metrics). Figures are saved in `reports/figures/` (`F_*.png`) and LaTeX tables in `reports/tables/`
(`T_F_*.tex`); see `reports/figures_and_tables.md`.
