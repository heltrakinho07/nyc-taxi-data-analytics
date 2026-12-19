# Phase 02 — Exploratory data analysis

[Home](../../README.md) | [Português](analysis.pt.md)

## Executive summary

Objective: describe taxi ridership and monetary patterns, systematically investigate extreme records and compare alternative filtering rules. This independent portfolio phase uses the same 22,699-record 2017 sample as Phase 01; it does not represent the complete city population. The SHA-256 of the original matches Phase 01.

Findings: March leads monthly trip counts (2,049), while May has the highest recorded monthly charges ($33,828.58). Q2 has 5,996 trips. Friday has the largest weekday count (3,413); day counts are not normalized by the number of occurrences of each weekday. The median trip duration is 11.18 minutes; its mean is 17.01 minutes, affected by long records. IQR flags 1,228 durations in the raw data. A conservative analytical screen selects 22,475 trips, with 224 excluded from that view (0.99%). Distance–fare correlation is 0.757 raw and 0.943 screened. This change reflects selection and is not an improvement in predictive accuracy.

Recommendation: preserve the raw dataset, keep review flags, validate suspicious measurements and accounting events with the data owner, and use multiple sensitivity views. Do not delete all IQR outliers; long trips can be legitimate. Use the raw net recorded charges for reconciliation and a clearly labelled screened sample for exploratory distance–fare relationships.

## PACE strategy (independent)

- **Plan:** Define stakeholder questions, source, units, accessibility requirements and scope.
- **Analyze:** Parse timestamps, derive time features, audit physical/financial anomalies, visualize distributions and temporal demand.
- **Construct:** Construct aggregate analytical views and visualizations; no predictive model in this phase.
- **Execute:** Communicate findings, propose an outlier strategy, and prepare a Tableau-ready export.

## Quality screening

Screening is a sensitivity rule, not a definitive cleaning decision. Keep only positive distance, fare, duration and passenger count, nonnegative recorded total, valid timestamps, nonduplicated rows, complete core variables and estimated speed ≤80 mph. The speed threshold is illustrative. Counts overlap. Negative and zero financial records may be legitimate credits, disputes or no-charge trips; they remain in raw financial summaries.

| Flag | Records |
| --- | --- |
| invalid_timestamp | 0 |
| nonpositive_duration | 27 |
| nonpositive_distance | 148 |
| nonpositive_fare | 20 |
| negative_total | 14 |
| nonpositive_passengers | 33 |
| speed_over_80_mph | 27 |
| duplicate_row | 0 |
| missing_core | 0 |

Phase 01 flagged 321 records using a different set of review rules. Phase 02 does not reverse that audit: this narrower analytical screen deliberately answers a different question.

## Outliers and sensitivity

IQR = Q3 − Q1. Flags are values strictly outside [Q1 − 1.5 × IQR, Q3 + 1.5 × IQR]. Calculate separately on the raw and screened scopes; IQR flags are not confirmed measurement errors.

### Original sample

| Metric | Q1 | Q3 | IQR | Lower | Upper | Below | Above | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| duration_minutes | 6.650 | 18.383 | 11.733 | -10.950 | 35.983 | 1 | 1227 | 1228 |
| trip_distance | 0.990 | 3.060 | 2.070 | -2.115 | 6.165 | 0 | 2527 | 2527 |
| fare_amount | 6.500 | 14.500 | 8.000 | -5.500 | 26.500 | 1 | 2063 | 2064 |
| total_amount | 8.750 | 17.800 | 9.050 | -4.825 | 31.375 | 5 | 2156 | 2161 |
| tip_amount | 0.000 | 2.450 | 2.450 | -3.675 | 6.125 | 0 | 1186 | 1186 |

### Screened sample

| Metric | Q1 | Q3 | IQR | Lower | Upper | Below | Above | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| duration_minutes | 6.742 | 18.467 | 11.725 | -10.846 | 36.054 | 0 | 1213 | 1213 |
| trip_distance | 1.000 | 3.090 | 2.090 | -2.135 | 6.225 | 0 | 2481 | 2481 |
| fare_amount | 6.500 | 14.500 | 8.000 | -5.500 | 26.500 | 0 | 2011 | 2011 |
| total_amount | 8.750 | 17.800 | 9.050 | -4.825 | 31.375 | 0 | 2106 | 2106 |
| tip_amount | 0.000 | 2.450 | 2.450 | -3.675 | 6.125 | 0 | 1155 | 1155 |

| Scope | Trips | Recorded total USD | Mean duration min | Median duration min | Mean fare USD | Distance–fare Pearson r |
| --- | --- | --- | --- | --- | --- | --- |
| Raw | 22,699 | 370,232.09 | 17.01 | 11.18 | 13.03 | 0.7566 |
| Screened | 22,475 | 363,771.62 | 17.09 | 11.25 | 12.92 | 0.9430 |
| Screened, duration ≤120 min | 22,428 | 362,637.08 | 14.42 | 11.23 | 12.90 | 0.9430 |
| Screened, duration inside IQR fences | 21,262 | 301,335.75 | 12.50 | 10.72 | 11.28 | 0.9301 |

![Duration boxplots](../../visualizations/phase_02/duration_boxplot.svg)

![Sensitivity comparison](../../visualizations/phase_02/sensitivity.svg)

The additional 120-minute cutoff removes 47 screened trips; duration-IQR filtering removes 1,213. The latter materially alters fare and distance averages and may censor legitimate long trips. Prefer raw summaries plus flagged/screened sensitivity; use the 120-minute and IQR variants for comparison only, pending review.

## Distributions and temporal patterns

![Histograms](../../visualizations/phase_02/histograms.svg)

![Monthly trends](../../visualizations/phase_02/monthly_trends.svg)

![Quarter and weekday](../../visualizations/phase_02/quarter_weekday.svg)

The following tables use raw trips and recorded charges, including potential refunds; cash tips are absent. Counts are sample counts, not exposure-adjusted demand rates.

### Month

| Month | Trips | Recorded total USD | Mean fare USD | Median duration min |
| --- | --- | --- | --- | --- |
| 1 | 1997 | 31,735.25 | 12.66 | 10.63 |
| 2 | 1769 | 28,937.89 | 13.01 | 11.02 |
| 3 | 2049 | 33,085.89 | 12.90 | 11.15 |
| 4 | 2019 | 32,012.54 | 12.65 | 10.87 |
| 5 | 2013 | 33,828.58 | 13.40 | 11.63 |
| 6 | 1964 | 32,920.52 | 13.47 | 11.65 |
| 7 | 1697 | 26,617.64 | 12.59 | 11.07 |
| 8 | 1724 | 27,759.56 | 12.93 | 10.98 |
| 9 | 1734 | 28,206.38 | 13.01 | 10.88 |
| 10 | 2027 | 33,065.83 | 12.97 | 11.35 |
| 11 | 1843 | 30,800.44 | 13.30 | 11.68 |
| 12 | 1863 | 31,261.57 | 13.41 | 11.30 |

### Quarter

| Quarter | Trips | Recorded total USD | Mean fare USD | Median duration min |
| --- | --- | --- | --- | --- |
| 1 | 5815 | 93,759.03 | 12.85 | 10.90 |
| 2 | 5996 | 98,761.64 | 13.17 | 11.35 |
| 3 | 5155 | 82,583.58 | 12.84 | 10.98 |
| 4 | 5733 | 95,127.84 | 13.22 | 11.43 |

### Weekday

| Weekday | Trips | Recorded total USD | Mean fare USD | Median duration min |
| --- | --- | --- | --- | --- |
| Monday | 2931 | 49,574.37 | 13.43 | 10.68 |
| Tuesday | 3198 | 52,527.14 | 13.05 | 11.32 |
| Wednesday | 3390 | 55,310.47 | 12.89 | 11.85 |
| Thursday | 3402 | 57,181.91 | 13.37 | 11.68 |
| Friday | 3413 | 55,818.74 | 12.98 | 11.63 |
| Saturday | 3367 | 51,195.40 | 12.35 | 10.65 |
| Sunday | 2998 | 48,624.06 | 13.18 | 10.18 |

### Hour

| Hour | Trips | Recorded total USD | Mean fare USD | Median duration min |
| --- | --- | --- | --- | --- |
| 0 | 737 | 12,078.01 | 13.01 | 10.27 |
| 1 | 525 | 7,772.33 | 11.80 | 9.35 |
| 2 | 386 | 5,875.24 | 12.17 | 9.71 |
| 3 | 287 | 4,731.38 | 13.53 | 9.92 |
| 4 | 235 | 4,276.47 | 14.79 | 9.20 |
| 5 | 235 | 5,682.34 | 19.50 | 8.28 |
| 6 | 499 | 8,115.45 | 13.07 | 8.02 |
| 7 | 857 | 12,387.86 | 11.54 | 9.50 |
| 8 | 1020 | 15,668.48 | 12.36 | 10.86 |
| 9 | 1112 | 17,530.00 | 12.87 | 12.01 |
| 10 | 1040 | 16,206.10 | 12.73 | 11.10 |
| 11 | 1088 | 17,822.91 | 13.32 | 11.84 |
| 12 | 1114 | 17,573.18 | 12.95 | 11.77 |
| 13 | 1127 | 18,039.89 | 13.14 | 11.85 |
| 14 | 1224 | 20,393.67 | 13.65 | 11.92 |
| 15 | 1167 | 19,626.54 | 13.80 | 12.48 |
| 16 | 1132 | 19,674.33 | 13.63 | 12.03 |
| 17 | 1216 | 21,053.27 | 13.54 | 12.18 |
| 18 | 1449 | 24,907.02 | 13.28 | 12.15 |
| 19 | 1454 | 22,634.96 | 12.03 | 11.45 |
| 20 | 1295 | 20,346.32 | 12.31 | 10.40 |
| 21 | 1281 | 20,891.51 | 12.77 | 11.15 |
| 22 | 1213 | 19,958.93 | 12.92 | 11.02 |
| 23 | 1006 | 16,985.90 | 13.48 | 10.91 |


## Taxi zones

| Top pickup zone ID | Trips | Top drop-off zone ID | Trips |
| --- | --- | --- | --- |
| 237 | 890 | 161 | 858 |
| 161 | 861 | 236 | 802 |
| 186 | 792 | 230 | 761 |
| 236 | 785 | 237 | 759 |
| 162 | 779 | 170 | 699 |
| 234 | 749 | 162 | 681 |
| 170 | 749 | 234 | 661 |
| 48 | 741 | 186 | 653 |
| 230 | 739 | 48 | 619 |
| 142 | 649 | 142 | 612 |

Zone IDs are nominal categories. Mapping polygons and names requires the official taxi-zone lookup and geometry, not yet joined.

## Tableau and distance–fare relationship

![Aggregate scatter plot](../../visualizations/phase_02/distance_fare_scatter.svg)

The public scatter uses 0.5-mile bins with at least five screened trips, each dot representing mean distance and fare, sized by record count. 47 bins cover 22,443 of the 22,475 screened trips; 15 small bins (32 trips) are suppressed from this public chart/export. No trip-level source records are published. The local pipeline also generates a trip-level file for a detailed Tableau scatter; keep that file local unless redistribution is explicitly authorized.

Use the [Tableau guide](../../tableau/README.md) and the [aggregate CSV](../../tableau/scatter_bins.csv). No Tableau Public workbook has been published.

## Reproducibility and limitations

Run src/eda.py with the authorized course sample; see the notebook and tests. Correlation is descriptive, not causal or predictive performance. Actual duration and distance are only known after a trip. A future model must avoid using total charge or fare-derived features to predict fare. No data were overwritten and no official course templates or submitted answers are distributed. This phase was produced with AI assistance.

[Notebook](../../notebooks/02_exploratory_data_analysis.ipynb) · [Python](../../src/eda.py) · [JSON](../../results/phase_02/summary.json)
