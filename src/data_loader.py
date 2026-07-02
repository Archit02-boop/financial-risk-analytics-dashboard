import yfinance as yf


def download_stock_data(tickers, start_date, end_date):
    """
    Download historical stock data using yfinance.

    Parameters:
        tickers (list): List of stock ticker symbols.
        start_date (str): Start date in YYYY-MM-DD format.
        end_date (str): End date in YYYY-MM-DD format.

    Returns:
        pandas.DataFrame: Closing price data for selected tickers.
    """
    data = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )

    prices = data["Close"]

    return prices