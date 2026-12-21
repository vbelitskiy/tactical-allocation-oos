# What survives out of sample

**Conclusion.** The two models that time the market, GEM and GTAA5, kept 38% of their published CAGR and trail buy-and-hold SPY and 60/40 on Sharpe ratio (return per unit of risk) over the same window: GEM 0.56 against 0.92, GTAA5 0.68 against 1.04. The one model that does not time, risk parity, kept its Sharpe ratio (0.87 to 0.96, or 0.72 against T-bills). Defense First has six months of data after publication, too few to test.

## Three choices every model makes

Returns come from what you hold, when you hold it, and how much of it.

| Model | Selection | Timing | Weight |
| --- | --- | --- | --- |
| Buy-and-hold | SPY | none | 100% |
| 60/40 | SPY, IEF | none | 60/40, rebalanced yearly |
| GEM | SPY, VEU or AGG | 12-month momentum vs. each other and T-bills | 100% in one asset |
| GTAA5 | SPY, EFA, IEF, GSG, VNQ | 200-day trend, per asset | 20% each if trending, else cash |
| Risk parity | SPY, IEF | none | set by how calm each asset has been (inverse 60-day volatility), no leverage |
| Defense First | SPY, DBC, GLD, TLT, UUP | blended 20–250-day momentum | 40/30/20/10 by rank, remainder to SPY |

Only risk parity varies weights without forecasting returns.

## Result

| | CAGR kept | Sharpe, published | Sharpe, after publication | Sharpe kept | Sharpe, SPY same window | Sharpe, 60/40 same window |
| --- | --- | --- | --- | --- | --- | --- |
| GTAA5 | 38% | 0.73 | 0.68 | 93% | 1.04 | 1.04 |
| GEM | 38% | 0.87 | 0.56 | 64% | 0.92 | 0.92 |
| Risk parity | n/a (unlevered) | 0.87 | 0.96 | 110% | 0.76 | 0.93 |

Our Sharpe ratio doesn't subtract a risk-free rate and the published ones do, so the real drop is at least as large as shown.

## What sits behind the numbers

**GTAA5 is mostly lower exposure.** It averaged 67% invested, and its Sharpe ratio did not improve (0.68 against 1.04 for SPY). Telling whether the trend rule adds anything beyond holding less would take a static version of the same five assets.

**GEM took SPY's full drawdown.** Its −33.72% max drawdown (Feb–Mar 2020) matches SPY's, because the 12-month signal was too slow to exit. It earned 6.57% CAGR against 13.42%. It held SPY in 70% of months, 92 of 132 (notebook 02).

**60/40 is mostly stocks.** Stocks account for 94% of its variance in 2004–2025 (notebook 01). Most up and down years are stock years.

**Risk parity was hit hardest by 2022.** SPY fell 18.2% and IEF 15.2%, and a fully invested two-asset portfolio had no diversification that year. Its 5.83% CAGR is unlevered, so it is not comparable to the paper's leveraged figure.

**Defense First's gains come from a different asset in each episode.** Over 2008–2025, inside the author's sample, its Sharpe ratio is 0.96: 0.48 in the first half and 1.53 in the second. TLT drove the COVID crash (+5.5 points, against −3.7 from SPY); DBC (+6.4 of +8.1) and UUP (+2.1) drove 2022 (notebook 05).

## Limitations

1. One ETF-era window with three equity drawdowns (2008, 2020, 2022).
2. ETF stand-ins (VEU, GSG, VNQ, a 200-day moving average for Faber's 10-month average).
3. No costs or taxes.
4. 2008–2025 comparisons for GEM, GTAA5 and Defense First overlap the authors' own samples, so they are not out-of-sample.
