# Executive summary — Taxi fare regression

**Objective.** Estimate metered trip fares from information available before a taxi journey, using the supplied 22,699-record 2017 sample.

**Method.** Historical mean route distance and duration, passenger count, rush-hour indicator and vendor are inputs to multiple linear regression. An exploratory benchmark uses all-record route averages; the rigorous alternative constructs training features out of fold and uses training-only route history for the test set. Unknown routes receive training-global averages. Scaling is fitted only on training data.

| Holdout | R² | MAE (USD) | RMSE (USD) |
|---|---:|---:|---:|
| Exploratory benchmark (capped fare) | 0.8683 | 2.13 | 3.79 |
| Leakage-aware (capped fare) | 0.6602 | 3.45 | 6.08 |
| Leakage-aware (original fare) | 0.6256 | 3.51 | 6.64 |

**Recommendation.** Use the leakage-aware figures when assessing real-world feasibility. About 8.59% of test trips use routes unseen in training. Separate tariff regimes, evaluate chronological and geographic holdouts, examine residual variance, multicollinearity and prediction intervals before operational use. The model is exploratory, not a deployed or guaranteed fare estimator.

Source: NYC TLC 2017 Yellow Taxi sample supplied by the learner. Independent, AI-assisted portfolio work.
