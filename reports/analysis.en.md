# NYC Taxi Data Analytics — Phase 01 report

[Home](../README.md) | [Português](analysis.pt.md)

## Executive summary

**Overview and objective.** Inspect the 2017 NYC Yellow Taxi sample, establish its quality and identify candidate variables for future fare estimation. The independent analysis used Python and Pandas to profile 22,699 trips and 18 original columns, verify completeness, screen anomalies and derive eight features.

**Results.** No missing cells, duplicate rows or failed datetime conversions were found. There are 321 unique flagged records (1.41%); flags are not confirmed errors. Recorded charges total $370,232.09; mean fare is $13.03 and median fare $9.50. Distance and fare correlate at 0.757. Seven of the 20 longest trips overlap with the 20 highest total charges.

**Next steps.** Confirm anomaly causes and sample representativeness; conduct deeper EDA; establish the timing and target of a prediction; use only variables available at prediction time; evaluate a baseline on held-out data. No predictive model is trained in this phase.

## PACE methodology

**Plan:** review the data dictionary, define the business objective and create reproducible inspection criteria. **Analyze:** inspect types, completeness, distributions, temporal patterns and quality flags. **Construct:** not applicable to this course-stage workflow; future modeling remains planned. **Execute:** communicate the results, limitations and next steps. This is independent portfolio documentation, not a filled course template.

## Data structure

22,699 records; 8 float64, 7 int64 and 3 object columns. All columns have 22,699 non-null values. Source identifiers are unique. Pickup and drop-off strings were converted to datetime without failures. Pickup dates range from 2017-01-01 to 2017-12-31. Numeric identifiers and codes are categorical, not meaningful continuous measures.

| Column | Original dtype | Description |
| --- | --- | --- |
| Unnamed: 0 | int64 | Source row identifier |
| VendorID | int64 | Technology provider code |
| tpep_pickup_datetime | object | Meter start date/time |
| tpep_dropoff_datetime | object | Meter end date/time |
| passenger_count | int64 | Passenger count |
| trip_distance | float64 | Distance in miles |
| RatecodeID | int64 | Final rate code |
| store_and_fwd_flag | object | Stored before forwarding (Y/N) |
| PULocationID | int64 | Origin taxi zone |
| DOLocationID | int64 | Destination taxi zone |
| payment_type | int64 | Payment method code |
| fare_amount | float64 | Meter fare in USD |
| extra | float64 | Additional charges |
| mta_tax | float64 | MTA tax |
| tip_amount | float64 | Recorded credit-card tip |
| tolls_amount | float64 | Tolls |
| improvement_surcharge | float64 | Improvement surcharge |
| total_amount | float64 | Recorded total excluding cash tips |

## Descriptive statistics

| Variable | Mean | Std. dev. | Min | Q1 | Median | Q3 | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| trip_distance (mi) | 2.91 | 3.65 | 0.00 | 0.99 | 1.61 | 3.06 | 33.96 |
| fare_amount (USD) | 13.03 | 13.24 | -120.00 | 6.50 | 9.50 | 14.50 | 999.99 |
| total_amount (USD) | 16.31 | 16.10 | -120.30 | 8.75 | 11.80 | 17.80 | 1200.29 |
| duration_minutes | 17.01 | 62.00 | -16.98 | 6.65 | 11.18 | 18.38 | 1439.55 |
| passenger_count | 1.64 | 1.29 | 0.00 | 1.00 | 1.00 | 2.00 | 6.00 |

The mean fare and duration exceed their medians; extreme values affect the mean. The fare range includes negative values and a $999.99 maximum. The largest total is $1,200.29 for a 2.60-mile trip. The longest distance is 33.96 mi, with a total of $150.30. The minimum total is −$120.30. Full ranked tables (20 highest/lowest totals and 20 longest trips) are generated locally by the pipeline, rather than redistributing course-sample rows.

## Data quality audit

| Screening rule | Records |
| --- | --- |
| Zero distance | 148 |
| Duration >120 min | 48 |
| Absolute component difference >$0.011 | 43 |
| Zero passengers | 33 |
| Nonpositive duration | 27 |
| Speed >80 mph | 27 |
| Negative fare | 14 |
| Negative total | 14 |
| Fare >$100 | 13 |
| Zero fare | 6 |
| Rate code outside 1–6 | 1 |

321 unique rows are flagged; 22,378 have none of these flags. Rules overlap. Thresholds (120 minutes, 80 mph, $100 and a $0.011 monetary reconciliation tolerance) are exploratory and should be validated with domain experts. Negative charges may reflect reversals, and zero distances or passengers may have legitimate or erroneous explanations. Do not delete records solely on these rules. No raw rows were removed.

## Temporal patterns

| Month | Trips |
| --- | --- |
| 1 | 1997 |
| 2 | 1769 |
| 3 | 2049 |
| 4 | 2019 |
| 5 | 2013 |
| 6 | 1964 |
| 7 | 1697 |
| 8 | 1724 |
| 9 | 1734 |
| 10 | 2027 |
| 11 | 1843 |
| 12 | 1863 |

| Hour | Trips |
| --- | --- |
| 00:00 | 737 |
| 01:00 | 525 |
| 02:00 | 386 |
| 03:00 | 287 |
| 04:00 | 235 |
| 05:00 | 235 |
| 06:00 | 499 |
| 07:00 | 857 |
| 08:00 | 1020 |
| 09:00 | 1112 |
| 10:00 | 1040 |
| 11:00 | 1088 |
| 12:00 | 1114 |
| 13:00 | 1127 |
| 14:00 | 1224 |
| 15:00 | 1167 |
| 16:00 | 1132 |
| 17:00 | 1216 |
| 18:00 | 1449 |
| 19:00 | 1454 |
| 20:00 | 1295 |
| 21:00 | 1281 |
| 22:00 | 1213 |
| 23:00 | 1006 |

March has the highest monthly count (2,049), July the lowest (1,697). The 19:00 hour has the highest count (1,454), and 04:00 and 05:00 tie at 235. These patterns are sample-specific.

## Payment and providers

| Payment | Trips | Share | Mean fare USD | Mean recorded tip USD |
| --- | --- | --- | --- | --- |
| 1 — Credit card | 15265 | 67.25% | 13.43 | 2.73 |
| 2 — Cash | 7267 | 32.01% | 12.21 | 0.00 |
| 3 — No charge | 121 | 0.53% | 12.19 | 0.00 |
| 4 — Dispute | 46 | 0.20% | 9.91 | 0.00 |

| Vendor | Trips | Share | Mean total USD |
| --- | --- | --- | --- |
| 1 | 10073 | 44.38% | 16.30 |
| 2 | 12626 | 55.62% | 16.32 |

Vendor 1 = Creative Mobile Technologies; Vendor 2 = VeriFone. Mean recorded totals are similar. Cash tips are not captured; zero recorded tips for cash do not imply zero actual tips.

| Passengers | Card trips | Card mean tip USD | All trips | All recorded mean tip USD |
| --- | --- | --- | --- | --- |
| 0 | 27 | 2.61 | 33 | 2.14 |
| 1 | 10977 | 2.71 | 16117 | 1.85 |
| 2 | 2168 | 2.83 | 3305 | 1.86 |
| 3 | 600 | 2.73 | 953 | 1.72 |
| 4 | 267 | 2.61 | 455 | 1.53 |
| 5 | 775 | 2.76 | 1143 | 1.87 |
| 6 | 451 | 2.64 | 693 | 1.72 |

Two passengers have the highest card-tip mean in this sample; no significance or causal claim is made.

## Correlation

| | trip_distance | fare_amount | total_amount |
|---|---:|---:|---:|
| trip_distance | 1.000 | 0.757 | 0.767 |
| fare_amount | 0.757 | 1.000 | 0.987 |
| total_amount | 0.767 | 0.987 | 1.000 |

Pearson correlation on raw records, including anomalies. Total includes fare and is not a legitimate predictor of fare. Actual distance and duration are post-trip measures; a pre-trip model needs estimates available before departure.

## Engineered variables

| Feature | Definition |
| --- | --- |
| duration_minutes | Drop-off minus pickup, in minutes |
| distance_km | Distance × 1.609344 |
| average_speed_mph | Distance divided by positive duration in hours |
| fare_per_mile | Nonnegative fare divided by positive distance |
| pickup_hour | Hour of pickup |
| pickup_month | Month of pickup |
| pickup_weekday | Day of week |
| is_weekend | Saturday or Sunday |

The review flag is a separate quality-control field, not one of the eight analytical features. Division by nonpositive denominators yields missing derived values intentionally. Keep actual fare and fare-derived metrics away from predictors for fare prediction.

## Reproducibility and limitations

The full 2017 dataset has roughly 113 million trips; the course sample has 22,699. The original activity introduction gives another row count, but the lab dictionary and actual CSV agree on 22,699. Representativeness has not been established. Additional traffic, weather, taxi zone geometry, event and estimated-route data could strengthen future analysis. No causal inference or production model is claimed.

Run the Python pipeline to generate detailed CSV outputs and five plots. The published aggregate JSON is a snapshot of the independently verified sample statistics. Official course documents and raw data are not included. This portfolio was developed with AI assistance.

[Python pipeline](../src/analyze.py) · [Notebook](../notebooks/01_data_inspection.ipynb) · [Aggregate JSON](../results/summary.json)
