import os
from datetime import date

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from src.data_loader import download_stock_data
from src.metrics import (
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_risk_metrics,
    calculate_correlation_matrix
)
MAX_TICKERS = 10

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="Financial Risk Analytics Dashboard",
    layout="wide"
)


# ---------------------------------------------------------
# Title and description
# ---------------------------------------------------------
st.title("Financial Risk Analytics Dashboard")

st.markdown(
    """
    This dashboard analyzes the historical risk-return behavior of selected stocks.
    
    It does **not** predict future stock prices. Instead, it uses historical price data
    to calculate financial metrics such as returns, volatility, Sharpe ratio,
    maximum drawdown, Value at Risk, and asset correlations.
    """
)


# ---------------------------------------------------------
# Sidebar inputs
# ---------------------------------------------------------
st.sidebar.header("Input Parameters")

ticker_input = st.sidebar.text_input(
    f"Enter stock tickers separated by commas, maximum {MAX_TICKERS}",
    value="AAPL, MSFT, GOOGL, AMZN, JPM"
)

st.sidebar.caption(
    "Example: AAPL, MSFT, GOOGL or RELIANCE.NS, TCS.NS, INFY.NS"
)

start_date = st.sidebar.date_input(
    "Start Date",
    value=date(2020, 1, 1)
)

end_date = st.sidebar.date_input(
    "End Date",
    value=date.today()
)

risk_free_rate = st.sidebar.number_input(
    "Risk-Free Rate",
    min_value=0.0,
    max_value=1.0,
    value=0.02,
    step=0.01
)

run_analysis = st.sidebar.button("Run Analysis")


# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------
def parse_tickers(ticker_text):
    """
    Convert comma-separated ticker input into a clean list.
    """
    return [ticker.strip().upper() for ticker in ticker_text.split(",") if ticker.strip()]


def plot_correlation_heatmap(correlation_matrix):
    """
    Create a correlation matrix heatmap using matplotlib.
    """
    fig, ax = plt.subplots(figsize=(8, 6))

    image = ax.imshow(correlation_matrix, interpolation="nearest")
    fig.colorbar(image, ax=ax, label="Correlation")

    ax.set_xticks(range(len(correlation_matrix.columns)))
    ax.set_xticklabels(correlation_matrix.columns, rotation=45)

    ax.set_yticks(range(len(correlation_matrix.columns)))
    ax.set_yticklabels(correlation_matrix.columns)

    ax.set_title("Stock Return Correlation Matrix")

    fig.tight_layout()
    return fig


def format_metrics(metrics):
    """
    Format metrics for better dashboard readability.
    """
    formatted = metrics.copy()

    percentage_columns = [
        "Annualized Return",
        "Annualized Volatility",
        "Max Drawdown",
        "VaR 95%"
    ]

    for col in percentage_columns:
        formatted[col] = formatted[col].apply(lambda x: f"{x:.2%}")

    formatted["Sharpe Ratio"] = formatted["Sharpe Ratio"].apply(lambda x: f"{x:.2f}")

    return formatted


# ---------------------------------------------------------
# Main dashboard logic
# ---------------------------------------------------------
if run_analysis:
    tickers = parse_tickers(ticker_input)

    if len(tickers) == 0:
        st.error("Please enter at least one valid ticker.")

    elif len(tickers) > MAX_TICKERS:
        st.error(
            f"Please enter {MAX_TICKERS} or fewer tickers. "
            "Too many stocks can make the charts and correlation matrix difficult to read."
        )

    elif start_date >= end_date:
        st.error("Start date must be earlier than end date.")

    else:
        with st.spinner("Downloading data and calculating metrics..."):
            try:
                prices = download_stock_data(
                    tickers,
                    str(start_date),
                    str(end_date)
                )

                daily_returns = calculate_daily_returns(prices)
                cumulative_returns = calculate_cumulative_returns(daily_returns)

                metrics, drawdown = calculate_risk_metrics(
                    daily_returns,
                    cumulative_returns,
                    risk_free_rate=risk_free_rate
                )

                correlation_matrix = calculate_correlation_matrix(daily_returns)

                os.makedirs("outputs", exist_ok=True)
                metrics.to_csv("outputs/risk_metrics.csv")

                st.success("Analysis completed successfully.")

                # ---------------------------------------------------------
                # Price trends
                # ---------------------------------------------------------
                st.subheader("Historical Stock Prices")
                st.line_chart(prices)

                # ---------------------------------------------------------
                # Cumulative returns
                # ---------------------------------------------------------
                st.subheader("Cumulative Returns")
                st.line_chart(cumulative_returns)

                # ---------------------------------------------------------
                # Risk metrics
                # ---------------------------------------------------------
                st.subheader("Risk Metrics Summary")
                st.dataframe(format_metrics(metrics), use_container_width=True)

                st.markdown(
                    """
                    **Metric interpretation:**
                    
                    - **Annualized Return:** estimated yearly return based on historical daily returns.
                    - **Annualized Volatility:** yearly fluctuation/risk of returns.
                    - **Sharpe Ratio:** risk-adjusted return.
                    - **Max Drawdown:** largest historical fall from a previous peak.
                    - **VaR 95%:** historical estimate of daily downside risk at the 95% confidence level.
                    """
                )

                # ---------------------------------------------------------
                # Drawdown
                # ---------------------------------------------------------
                st.subheader("Drawdown")
                st.line_chart(drawdown)

                # ---------------------------------------------------------
                # Correlation matrix
                # ---------------------------------------------------------
                st.subheader("Correlation Matrix")
                st.dataframe(correlation_matrix, use_container_width=True)

                fig = plot_correlation_heatmap(correlation_matrix)
                st.pyplot(fig)

                # ---------------------------------------------------------
                # Download metrics
                # ---------------------------------------------------------
                with open("outputs/risk_metrics.csv", "rb") as file:
                    st.download_button(
                        label="Download Risk Metrics CSV",
                        data=file,
                        file_name="risk_metrics.csv",
                        mime="text/csv"
                    )

            except Exception as e:
                st.error("Something went wrong while running the analysis.")
                st.exception(e)

else:
    st.info("Enter parameters in the sidebar and click **Run Analysis**.")