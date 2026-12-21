# Tactical allocation, out of sample

Four published tactical allocation models and a 60/40 benchmark, re-run on data after each paper's publication date. The question: how much of the published performance survives?

| Model | Version | Window | CAGR | Volatility | Sharpe | Max drawdown |
| --- | --- | --- | --- | --- | --- | --- |
| 60/40 benchmark | This repo | 2004–2025 | 8.18% | 8.76% | 0.94 | −29.76% |
| GTAA5 (Faber, 2006) | Published | 1973–2012 | 10.48% | 6.99% | 0.73 | −9.54% |
| | After publication | 2013–2025 | 3.98% | 5.98% | 0.68 | −12.33% |
| | SPY, same window | 2013–2025 | 14.55% | 14.12% | 1.04 | −33.72% |
| | 60/40, same window | 2013–2025 | 9.42% | 9.05% | 1.04 | −21.43% |
| GEM (Antonacci, 2014) | Published | 1974–2013 | 17.43% | 12.64% | 0.87 | −22.72% |
| | After publication | 2015–2025 | 6.57% | 12.78% | 0.56 | −33.72% |
| | SPY, same window | 2015–2025 | 13.42% | 14.95% | 0.92 | −33.72% |
| | 60/40, same window | 2015–2025 | 8.70% | 9.54% | 0.92 | −21.43% |
| Risk parity (Qian, 2006) | Published ¹ | 1983–2004 | 8.4% ¹ | 9.6% | 0.87 | n/a |
| | After publication | 2006–2025 | 5.83% | 6.14% | 0.96 | −19.52% |
| | SPY, same window | 2006–2025 | 10.81% | 15.06% | 0.76 | −55.19% |
| | 60/40, same window | 2006–2025 | 8.35% | 9.07% | 0.93 | −29.76% |
| Defense First (Carlson, Jul 2025) | Published | 1986–Jun 2025 | 10.87% | 8.50% | 0.89 | −14.81% |
| | After publication ² | Jul–Dec 2025 | too short to measure | | | |

- Published rows are the figures printed in each source. The other rows come from the notebooks: CAGR and max drawdown from daily values, volatility and Sharpe from monthly returns.
- Each author uses their own risk-free rate in the Sharpe ratio. Ours uses none, so the Sharpe drops shown here are a minimum. Faber's own out-of-sample Sharpe for 2006–12 was 0.61.
- "SPY, same window" is buy-and-hold SPY and "60/40, same window" is rebalanced at year-end. Both are computed the same way as the model rows.
- GEM's non-U.S. stocks asset is VEU (FTSE All-World ex-US), standing in for MSCI ACWI ex-U.S.

¹ Not a strategy per se. Return is the arithmetic mean excess return over T-bills for "Risk Parity I" (23/77 stocks/bonds at 1.8× leverage, volatility-matched to 60/40), not a CAGR. The same chapter's 60/40: 6.4% / 9.6% / 0.67. "Published 2006" is Qian's paper *On the Financial Interpretation of Risk Contribution*; the published figures are from his 2016 book.

² Only Jul–Dec 2025 post-dates publication, too short to measure. The ETF replication for Jul 2008–2025 lies inside the author's window, so it checks the replication, not out-of-sample decay: CAGR 8.47%, volatility 8.92%, Sharpe 0.96 (0.83 against BIL's 1.18% CAGR), max drawdown −23.51%.

## Notebooks

The [memo](memo.md) summarizes what the results say. Each notebook runs one model or one question:

- [00 – How do the six models compare over the same years?](notebooks/00-models-comparison.ipynb)
- [01 – In a 60/40 portfolio, how much of the risk comes from bonds?](notebooks/01-sixty-forty-risk-contribution.ipynb)
- [02 – How much of GEM's published performance survived?](notebooks/02-global-equity-momentum.ipynb)
- [03 – How much of GTAA5's published performance survived?](notebooks/03-global-tactical-asset-allocation-5.ipynb)
- [04 – Does risk parity's Sharpe ratio hold up with ETFs?](notebooks/04-stocks-bonds-risk-parity.ipynb)
- [05 – Do Defense First's published results reproduce?](notebooks/05-defense-first-tactical-allocation.ipynb)

## Data

The notebooks read `data/prices.parquet`, which is not in the repo. It holds daily Yahoo Finance adjusted closes (dividends reinvested) for the 12 ETFs, 2000-01-01 to 2025-12-31. If the file is missing, `load_prices()` in `src/common.py` downloads it with `yfinance` (listed in `requirements.txt`). To build it by hand:

```python
from pathlib import Path
import yfinance as yf

tickers = ['AGG', 'BIL', 'DBC', 'EFA', 'GLD', 'GSG', 'IEF', 'SPY', 'TLT', 'UUP', 'VEU', 'VNQ']
px = yf.download(tickers, start='2000-01-01', end='2026-01-01', auto_adjust=True, progress=False)['Close']
Path('data').mkdir(exist_ok=True)
px[tickers].to_parquet('data/prices.parquet')
```

Yahoo restates adjusted prices when later dividends are paid, so price levels shift by a constant factor (up to 0.7% for IEF in a December 2026 re-pull). Daily returns, and so every number here, did not change (largest difference 5e-6 in a day's return).

## References

- Faber, M. T., *A Quantitative Approach to Tactical Asset Allocation*, May 2006 (*Journal of Wealth Management*, 2007); update Feb 2013 (source of the figures above).
- Antonacci, G., *Dual Momentum Investing* (2014), Tables 8.4 and 8.5, 1974–2013.
- Qian, E., *Risk Parity Fundamentals* (2016), Tables 1.6 and 1.8, Russell 1000 / Lehman Aggregate, 1983–2004.
- Qian, E., *On the Financial Interpretation of Risk Contribution* (2006).
- Carlson, T. D., *Defense First: A Multi-Asset Tactical Model for Adaptive Downside Protection*, Jul 2025.

Research only, not investment advice.
