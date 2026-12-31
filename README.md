# NYC Taxi Data Analytics

**English** | [Português](README.pt.md)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat) ![SciPy](https://img.shields.io/badge/SciPy-0054A6?style=flat&logo=scipy) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter) ![Streamlit](https://img.shields.io/badge/Streamlit-ready-FF4B4B?style=flat&logo=streamlit) ![Plotly](https://img.shields.io/badge/Plotly-dashboard-3F4F75?style=flat&logo=plotly)

Independent, AI-assisted learning portfolio inspired by the Google Advanced Data Analytics Professional Certificate (Foundations of Data Science). This project investigates the 2017 NYC Yellow Taxi trip sample and prepares the data for future fare prediction. It is not an official course solution or a deployed prediction system.

## Phase 01 — Data inspection and preparation

| Metric | Result |
|---|---:|
| Trips | 22,699 |
| Original columns | 18 |
| Missing cells / duplicate rows | 0 / 0 |
| Unique records flagged for review | 321 (1.41%) |
| Engineered features | 8 |
| Recorded total charges | $370,232.09 |
| Mean fare / median fare | $13.03 / $9.50 |
| Mean distance | 2.91 mi |
| Median duration | 11.18 min |
| Pearson distance–fare correlation | 0.757 |

The supplied CSV is a sample of the 2017 taxi records, not the full NYC trip population. Flags are screening indicators, not confirmed errors.

## Explore the project

- [Results and methodology (EN)](reports/analysis.en.md) · [PT](reports/analysis.pt.md)
- [Bilingual analysis notebook](notebooks/01_data_inspection.ipynb)
- [Reproducible Python pipeline](src/analyze.py)
- [Data source and setup](data/README.md)
- [Aggregate results](results/summary.json)

- [Bilingual charts and visualizations](visualizations/README.md)

## Reproduce locally

```bash
git clone https://github.com/heltrakinho07/nyc-taxi-data-analytics.git
cd nyc-taxi-data-analytics
python -m venv .venv
# Activate your virtual environment before installing
python -m pip install -r requirements.txt
# Place your authorized sample at data/2017_Yellow_Taxi_Trip_Data.csv
python src/analyze.py data/2017_Yellow_Taxi_Trip_Data.csv
jupyter notebook notebooks/01_data_inspection.ipynb
```

The pipeline preserves raw records and generates aggregate CSV tables, quality flags counts, plots, and JSON in `outputs/`. The sample and official course templates are intentionally excluded from this public repository.

## Phase 02 — Exploratory data analysis and visualization

Executed on the original sample: 22,475 trips in the screened view, 224 flagged (0.99%), and 1,228 raw duration IQR flags. No extreme records were deleted from the source.

- [EDA report (EN)](reports/phase_02/analysis.en.md) · [PT](reports/phase_02/analysis.pt.md)
- [Executive summary (EN)](reports/phase_02/executive_summary.en.md) · [PT](reports/phase_02/executive_summary.pt.md)
- [Executed bilingual notebook](notebooks/02_exploratory_data_analysis.ipynb) · [Python code](src/eda.py) · [Results JSON](results/phase_02/summary.json)
- [Six-chart gallery](visualizations/phase_02/README.md)
- [Tableau: aggregate CSV and guide](tableau/README.md) — Tableau Public workbook not yet published.

```bash
python src/eda.py data/2017_Yellow_Taxi_Trip_Data.csv
jupyter notebook notebooks/02_exploratory_data_analysis.ipynb
```

## Phase 03 — Statistical inference

The supplied CSV matches Phase 02 (22,699 trips, not the 408,294 in the course description). Welch's two-sided t-test compared metered fares for credit card (15,265 trips; $13.43 mean) and cash (7,267 trips; $12.21 mean). Difference: $1.22, 95% CI $0.87–$1.56, p=6.80e-12; Hedges g=0.092. Screening and standard-rate sensitivity preserve the positive association. This is observational, not a randomized A/B test or causal evidence.

- [Notebook](notebooks/03_statistical_inference.ipynb) · [Python](src/inference.py) · [Results](results/phase_03/summary.json)
- [Analysis EN](reports/phase_03/analysis.en.md) · [PT](reports/phase_03/analysis.pt.md) · [Executive summaries](reports/phase_03/)
- [Confidence intervals](visualizations/phase_03/welch_confidence_intervals.svg) · [Fare distribution](visualizations/phase_03/fare_distribution.svg)
- [Streamlit and Plotly dashboard](dashboard/README.md) · [Standalone HTML](docs/index.html) (static-hosting ready, not deployed). Tableau is optional only.

```bash
python src/inference.py data/2017_Yellow_Taxi_Trip_Data.csv
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

## Phase 04 — Multiple linear regression

Executed on the 22,699-trip sample. The exploratory full-sample benchmark achieves R² 0.8683 (MAE $2.13), but it uses test observations when calculating route averages. Training-only route statistics and out-of-fold training features give a more rigorous R² 0.6602 and MAE $3.45 on capped fares, or R² 0.6256 and MAE $3.51 on original fares. This is an exploratory analysis, not a production fare estimator.

- [Regression notebook](notebooks/04_fare_regression.ipynb) · [Python](src/regression.py) · [Aggregate results](results/phase_04/summary.json)
- [Executive summary EN](reports/phase_04/executive_summary.en.md) · [PT](reports/phase_04/executive_summary.pt.md)

```bash
python src/regression.py
jupyter notebook notebooks/04_fare_regression.ipynb
```

## Roadmap

- [x] Phase 01: Data inspection, quality audit, feature engineering and preliminary descriptive analysis.
- [x] Phase 02: Exploratory data analysis and Python visualizations; Tableau-ready CSV.
- [x] Python-first visualization approach; Tableau guide retained as optional.
- [x] Phase 03: Statistical inference and hypothesis testing.
- [x] Aggregate dashboard source (Streamlit and Plotly HTML); live hosting pending.
- [x] Phase 04: Regression and baseline fare estimation; leakage-aware validation.
- [ ] Phase 05: Machine learning evaluation.
- [ ] Optional: GIS-based taxi-zone mobility dashboard.

## Attribution and limitations

Source: [NYC Open Data — 2017 Yellow Taxi Trip Data](https://data.cityofnewyork.us/Transportation/2017-Yellow-Taxi-Trip-Data/biws-g3hs), originally collected by NYC TLC. Course sample supplied by the learner. Cash tips are not captured; correlations are descriptive, not causal. Actual distance and duration are not known before a trip, and total charges incorporate fare. Avoid target leakage in future modeling. Independent portfolio documentation and code prepared with AI assistance; official coursework remains separate.
