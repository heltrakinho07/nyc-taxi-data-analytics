# Phase 03 — Statistical inference

**Question.** Are mean metered fares different for credit-card and cash trips in the supplied NYC 2017 sample? The course webpage describes 408,294 rows, but the supplied CSV contains 22,699 rows. Its SHA-256 matches Phase 02 exactly.

**Method.** H0: the two population mean fares are equal. H1: they differ. We compare payment codes 1 and 2 using Welch's two-sided independent-sample t-test at alpha=0.05, without assuming equal variance. Other payment codes (167 trips) are excluded from the comparison. The main analysis retains all finite fares in the two groups, including anomalous values. Sensitivity analysis uses Phase 02's screened view and the standard rate-code subset. Report the unstandardized difference, 95% Welch t-interval and Hedges g (pooled-SD standardized effect).

| Scope | Card n | Cash n | Card mean | Cash mean | Difference | 95% CI | p-value |
|---|---:|---:|---:|---:|---:|---:|---:|
| Raw | 15,265 | 7,267 | $13.43 | $12.21 | $1.22 | [$0.87, $1.56] | 6.80e-12 |
| Screened | 15,163 | 7,195 | $13.25 | $12.18 | $1.07 | [$0.77, $1.37] | 1.76e-12 |
| Screened, standard rate | 14,768 | 7,037 | $12.14 | $11.23 | $0.91 | [$0.68, $1.14] | 1.86e-14 |

**Interpretation.** The raw t statistic is 6.867 and Hedges g is 0.092. A statistically detectable difference is small relative to within-group variability. Large sample size contributes to precision; correlation and significance do not demonstrate causality. Payment choice is observational, not randomized. Travel distance, time, fare class, location and customer behavior may confound the comparison, and repeat-trip clustering cannot be assessed without appropriate identifiers. Standard rate filtering is sensitivity analysis, not adjustment for all confounders. The CI is conditional on the independent-observation model and representativeness is not established.

**Recommendation.** Do not encourage card payment as a fare-increase causal intervention based on these results. Investigate distance, time, location and rate code, and use a suitable randomized or quasi-experimental design for causal questions. Keep raw anomalies auditable.
