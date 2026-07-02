import numpy as np
import pandas as pd


def calculate_daily_returns(prices):
    """
    Calculate daily percentage returns from price data.
    """
    return prices.pct_change().dropna()


def calculate_cumulative_returns(daily_returns):
    """
    Calculate cumulative returns from daily returns.
    """
    return (1 + daily_returns).cumprod() - 1


def calculate_risk_metrics(daily_returns, cumulative_returns, risk_free_rate=0.02):
    """
    Calculate key financial risk-return metrics.

    Metrics:
    - Annualized Return
    - Annualized Volatility
    - Sharpe Ratio
    - Maximum Drawdown
    - Historical 95% Value at Risk
    """
    trading_days = 252

    annualized_return = daily_returns.mean() * trading_days
    annualized_volatility = daily_returns.std() * np.sqrt(trading_days)

    sharpe_ratio = (annualized_return - risk_free_rate) / annualized_volatility

    running_max = cumulative_returns.cummax()
    drawdown = (cumulative_returns - running_max) / (1 + running_max)
    max_drawdown = drawdown.min()

    var_95 = daily_returns.quantile(0.05)

    metrics = pd.DataFrame({
        "Annualized Return": annualized_return,
        "Annualized Volatility": annualized_volatility,
        "Sharpe Ratio": sharpe_ratio,
        "Max Drawdown": max_drawdown,
        "VaR 95%": var_95
    })

    return metrics, drawdown


def calculate_correlation_matrix(daily_returns):
    """
    Calculate correlation matrix of stock daily returns.
    """
    return daily_returns.corr()