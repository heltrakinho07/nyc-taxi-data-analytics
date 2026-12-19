# Executive summary — NYC taxi trips (2017)
**Phase 02 · Exploratory data analysis · Independent portfolio**

## Objective
Understand the supplied 22,699-trip sample, find potential data-quality issues, characterize ridership and recorded charges, and recommend an evidence-based outlier strategy.

## Main findings
| Indicator | Result |
|---|---:|
| Original trips | 22,699 |
| Trips flagged by analytical screen | 224 (0.99%) |
| Median duration | 11.18 min |
| Raw IQR duration flags | 1,228 |
| Peak sample month / quarter | March (2,049) / Q2 (5,996) |
| Highest monthly recorded charges | May ($33,828.58) |
| Raw / screened distance–fare Pearson r | 0.757 / 0.943 |

![Aggregate distance–fare scatter; each dot is a 0.5-mile bin of at least five trips](../../visualizations/phase_02/distance_fare_scatter.svg)

## Recommendation
Protect the original data. Review nonpositive measurements and fares, passenger counts, and implausible speeds. Treat IQR as an investigation flag, not an automatic deletion rule. A screen retains 22,475 trips; excluding all screened duration-IQR outliers retains only 21,262 and reduces mean fare from $12.92 to $11.28. Report original net charges separately from screened analytical estimates.

## Next steps and limitations
Validate exception causes with the data owner, join taxi-zone geometry, and develop a future leakage-safe baseline. The historical sample is not a city-wide census; cash tips are absent and correlation is not predictive performance. Public scatter points are aggregated (47 bins, 22,443 trips; 32 suppressed). A Tableau-ready CSV is available; the Tableau Public workbook is not yet published.

[Full analysis](analysis.en.md) · [Tableau guide](../../tableau/README.md) · [Português](executive_summary.pt.md)
