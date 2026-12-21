from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd

UNIVERSE = ['AGG', 'BIL', 'DBC', 'EFA', 'GLD', 'GSG', 'IEF', 'SPY', 'TLT', 'UUP', 'VEU', 'VNQ']
ROOT = Path(__file__).resolve().parent.parent   # repo root
CACHE = ROOT / 'data' / 'prices.parquet'


def load_prices(tickers: list[str]) -> pd.DataFrame:
    """Adjusted closes for `tickers`, from the first day all of them trade. One download covers every notebook."""
    if not CACHE.exists():
        import yfinance as yf
        CACHE.parent.mkdir(exist_ok=True)
        yf.download(
            UNIVERSE,
            start='2000-01-01',
            end='2026-01-01',   # end is exclusive, so the last bar is 2025-12-31
            auto_adjust=True,
            progress=False,
        )['Close'][UNIVERSE].to_parquet(CACHE)
    return pd.read_parquet(CACHE)[tickers].dropna()


def equity(
        prices: pd.DataFrame,
        weights: pd.DataFrame | pd.Series,
        rebalance: str | None = "YE",
        initial_value: float = 1.0,
    ) -> pd.Series:
    """
    Compute the equity curve of a periodically rebalanced portfolio with weight drift.

    Parameters
    ----------
    prices : pd.DataFrame
        DatetimeIndex DataFrame of asset prices (columns = asset names).
    weights : pd.DataFrame or pd.Series
        Target weights (columns = asset names) dated by the day the decision is known.
        At each rebalance date the latest row dated on or before it is used.
        A Series is constant target weights. Weights summing to less than 1 leave
        the remainder in cash at 0% return.
    rebalance : str or None, default "YE"
        Pandas offset alias for rebalancing frequency (e.g. "YE", "QE", "ME",
        "W", "D", or period-start aliases like "YS", "MS"). Use None for buy-and-hold.
    initial_value : float, default 1.0
        Starting value of the equity curve.

    Returns
    -------
    pd.Series
        Portfolio equity curve indexed like `prices`.
    """

    if isinstance(weights, pd.Series):
        weights = pd.DataFrame([weights], index=prices.index[:1])

    # Map calendar rebalance periods to actual trading dates in `prices`
    if rebalance is not None:
        resampler = prices.index.to_series().resample(rebalance)
        rebal_dates = resampler.first() if rebalance.endswith("S") else resampler.last()
        is_rebal = pd.Series(prices.index.isin(rebal_dates.dropna()),
        index=prices.index)
    else:
        is_rebal = pd.Series(False, index=prices.index)
    is_rebal.iloc[0] = True

    # Anchor prices = prices at the most recent rebalance date strictly before each bar
    anchor_prices = prices.where(is_rebal).ffill().shift(1)
    anchor_prices.iloc[0] = prices.iloc[0]

    # Same for weights: the target set at that rebalance date
    rebal_weights = weights.reindex(prices.index, method="ffill").where(is_rebal, axis=0)
    anchor_weights = rebal_weights.ffill().shift(1)
    anchor_weights.iloc[0] = rebal_weights.iloc[0]

    # Growth factor since the last rebalance (weights drift naturally with prices);
    # the unallocated part (1 - sum of weights) is cash that does not grow
    period_growth = (prices / anchor_prices * anchor_weights).sum(axis=1) + (1 - anchor_weights.sum(axis=1))

    # Compound portfolio value at each rebalance boundary, then scale intra-period drift
    rebal_compound = period_growth.where(is_rebal, 1.0).cumprod()
    base_value = rebal_compound.shift(1, fill_value=1.0)

    nav = initial_value * base_value * period_growth
    nav.name = "NAV"
    return nav


def drawdown(nav: pd.Series) -> pd.Series:
    return nav / nav.cummax() - 1


def plot_nav_dd(nav: pd.Series, title: str) -> None:
    dd = drawdown(nav)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True,
                                   gridspec_kw={'height_ratios': [3, 1]})

    ax1.plot(nav)
    ax1.set_title(f'{title} (growth of 1)')
    ax1.grid(alpha=.3)

    ax2.fill_between(dd.index, dd, 0, color='tab:red', alpha=.5)
    ax2.set_title(f'Drawdown (max {dd.min():.1%})')
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter(1.0, decimals=0))
    ax2.grid(alpha=.3)

    plt.tight_layout()
    plt.show()


def metrics(nav: pd.Series, name: str) -> pd.DataFrame:
    """CAGR, volatility, max drawdown and Sharpe (no risk-free rate) from month-end NAV."""
    years = (nav.index[-1] - nav.index[0]).days / 365.0
    r = pd.concat([nav.iloc[:1], nav.resample('ME').last()]).pct_change().dropna()

    return pd.DataFrame({
        'CAGR, %': [100 * ((nav.iloc[-1] / nav.iloc[0]) ** (1 / years) - 1)],
        'Volatility, %': [100 * r.std() * 12 ** .5],
        'Max drawdown, %': [100 * drawdown(nav).min()],
        'Sharpe': [r.mean() / r.std() * 12 ** .5],
    }, index=[name]).round(2)
