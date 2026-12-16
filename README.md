# Global Superstore — Retail Analytics & Profitability Forecasting

UAB · Master's Degree in Modelling for Science and Engineering · Research and Innovation, Python module.

A consultancy-style study of a fictional global retailer, using the public *Global Superstore* dataset
(51,290 order lines, 2011–2014). It answers four client questions:

1. Where does the company lose money?
2. Are discounts worth it?
3. Can we tell, before accepting it, whether an order will be profitable? (margin model)
4. How much will we sell next year? (sales forecast)

The full report (PDF) explains the methods and results.

## Set-up

Requires Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt    # also installs the project code (src/superstore) as a package
```

Download `Global_Superstore2.csv` from Kaggle and place it in `data/raw/` (the raw data are not stored in
the repository). Optionally, run `pytest` to check the loading and cleaning code.

## Run the notebooks in this order

| Notebook | What it does |
|---|---|
| `notebooks/01_data_audit.ipynb` | Data audit, cleaning and new variables. Creates `data/interim/orders.parquet`, used by the EDA notebooks. **Run it first.** |
| `notebooks/02_eda_judit.ipynb` | General overview, correlations, losses and price increases (Q1) |
| `notebooks/02_eda.ipynb` | Discounts, seasonality and urgent shipments (Q2) |
| `notebooks/03_margin_model.ipynb` | Margin model (Q3): baseline, linear regression, random forest and a loss classifier |
| `notebooks/04_sales_forecast.ipynb` | Sales forecast (Q4): seasonal naive, regression with trend and month, gradient boosting and Holt-Winters; also profit and sales by category |

Each notebook runs from top to bottom with *Run all*. The random seed is fixed (`random_state = 42`).
Figures are saved in `reports/figures/` and model tables in `reports/tables/`.

## Repository layout

```
data/            raw/ (Kaggle file, not in git), interim/, processed/
notebooks/       one notebook per analysis
src/superstore/  shared code: loading, cleaning, features, models, evaluation, figure style
tests/           automatic tests (pytest)
reports/         figures/ and tables/ used in the report
docs/            shared style prompt used with generative AI
```

## Team

Paula Plana · Judit Serralta · Mireia Folch · Alejandro Velardo
