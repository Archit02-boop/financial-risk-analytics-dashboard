# Financial Risk Analytics Dashboard

A Python-based financial analytics project that analyzes the historical risk-return behavior of selected stocks using standard financial risk metrics and visualizations.

The project does **not** predict future stock prices. Instead, it focuses on historical performance analysis using returns, volatility, Sharpe ratio, maximum drawdown, Value at Risk, and correlation analysis.

## Project Objective

The goal of this project is to evaluate the historical performance and risk profile of multiple stocks or portfolios using Python-based data analysis.

The dashboard helps answer questions such as:

- How has a stock performed historically?
- Which stock had higher volatility?
- Which stock had better risk-adjusted returns?
- What was the maximum historical drawdown?
- How correlated are the selected assets?
- How much downside risk is visible from historical data?

## Features

- Download historical stock data using Yahoo Finance
- Analyze multiple stocks at once
- Supports custom ticker input
- Supports custom date range
- Allows risk-free rate input for Sharpe Ratio calculation
- Supports up to 10 tickers at a time for readability
- Calculates daily and cumulative returns
- Calculates annualized return and annualized volatility
- Calculates Sharpe Ratio
- Calculates maximum drawdown
- Calculates historical 95% Value at Risk
- Generates stock return correlation matrix
- Provides an interactive Streamlit dashboard
- Allows CSV download of risk metrics

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- yfinance
- Streamlit

## Project Structure

```text
Financial_Risk_Analytics_Dashboard/
│
├── outputs/
│   ├── correlation_matrix.png
│   ├── cumulative_returns.png
│   ├── drawdown.png
│   ├── price_trend.png
│   └── risk_metrics.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── metrics.py
│   └── visualization.py
│
├── app.py
├── risk_analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## Metrics Used

### Annualized Return

Annualized return estimates the yearly return based on historical daily returns.

### Annualized Volatility

Annualized volatility measures the yearly fluctuation or risk of returns.

### Sharpe Ratio

Sharpe Ratio measures risk-adjusted return.

```text
Sharpe Ratio = (Annualized Return - Risk-Free Rate) / Annualized Volatility
```

A higher Sharpe Ratio generally indicates better return per unit of risk.

### Maximum Drawdown

Maximum drawdown measures the largest historical fall from a previous peak.

It helps identify the worst downside movement during the selected time period.

### Value at Risk, VaR 95%

Historical 95% Value at Risk estimates downside risk using historical daily returns.

For example, a VaR 95% value of `-2.5%` means that historically, the stock lost more than 2.5% on around 5% of trading days.

### Correlation Matrix

The correlation matrix shows how closely selected stocks move with each other.

This is useful for understanding diversification. If all selected stocks are highly correlated, the portfolio may have weaker diversification benefits.

## How to Run Locally

Clone the repository:

```bash
git clone <your-repository-link>
cd Financial_Risk_Analytics_Dashboard
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

## Example Tickers

US stocks:

```text
AAPL, MSFT, GOOGL, AMZN, JPM
```

Indian stocks:

```text
RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, ICICIBANK.NS
```

The dashboard supports up to 10 tickers at a time to keep the visualizations readable.

## Outputs

The project generates the following outputs:

- Historical stock price chart
- Cumulative returns chart
- Drawdown chart
- Correlation matrix
- Risk metrics CSV file

These outputs are saved inside the `outputs/` folder.

## Dashboard Overview

The Streamlit dashboard allows users to:

- Enter comma-separated stock tickers
- Select a custom start date and end date
- Set the risk-free rate
- Run historical risk-return analysis
- View stock price trends
- View cumulative returns
- View a risk metrics summary table
- View drawdown behavior
- View stock return correlations
- Download the risk metrics as a CSV file

## Limitations

- The project uses historical data and does not predict future stock prices.
- Results depend on data availability from Yahoo Finance.
- The analysis does not include transaction costs, taxes, slippage, or portfolio rebalancing.
- The Sharpe Ratio assumes a user-defined constant risk-free rate.
- The dashboard is designed for comparison and educational analysis, not financial advice.
- Very large ticker lists are restricted to keep visualizations readable.

## Future Improvements

- Add portfolio weight allocation
- Add equal-weighted portfolio analysis
- Add benchmark comparison such as S&P 500 or NIFTY 50
- Add rolling volatility and rolling Sharpe Ratio
- Add rolling correlation analysis
- Add sector-wise comparison
- Add portfolio optimization
- Deploy the dashboard using Streamlit Community Cloud

## Disclaimer

This project is for educational and analytical purposes only. It does not provide investment advice, trading signals, or stock recommendations.