# NYC Taxi Data Analytics

**English** | [Português](README.pt.md)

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

## Roadmap

- [x] Phase 01: Data inspection, quality audit, feature engineering and preliminary descriptive analysis.
- [x] Phase 02: Exploratory data analysis and Python visualizations; Tableau-ready CSV.
- [ ] Publish the Tableau Public workbook.
- [ ] Phase 03: Statistical inference and hypothesis testing.
- [ ] Phase 04: Regression and baseline fare estimation.
- [ ] Phase 05: Machine learning evaluation.
- [ ] Optional: GIS-based taxi-zone mobility dashboard.

## Attribution and limitations

Source: [NYC Open Data — 2017 Yellow Taxi Trip Data](https://data.cityofnewyork.us/Transportation/2017-Yellow-Taxi-Trip-Data/biws-g3hs), originally collected by NYC TLC. Course sample supplied by the learner. Cash tips are not captured; correlations are descriptive, not causal. Actual distance and duration are not known before a trip, and total charges incorporate fare. Avoid target leakage in future modeling. Independent portfolio documentation and code prepared with AI assistance; official coursework remains separate.
