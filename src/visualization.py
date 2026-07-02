import matplotlib.pyplot as plt


def plot_price_trends(prices, output_path=None):
    """
    Plot historical stock prices.
    """
    prices.plot(title="Historical Stock Prices")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.grid(True)

    if output_path:
        plt.savefig(output_path, bbox_inches="tight")

    plt.show()


def plot_cumulative_returns(cumulative_returns, output_path=None):
    """
    Plot cumulative returns.
    """
    cumulative_returns.plot(title="Cumulative Returns")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return")
    plt.grid(True)

    if output_path:
        plt.savefig(output_path, bbox_inches="tight")

    plt.show()


def plot_drawdown(drawdown, output_path=None):
    """
    Plot drawdown chart.
    """
    drawdown.plot(title="Drawdown")
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.grid(True)

    if output_path:
        plt.savefig(output_path, bbox_inches="tight")

    plt.show()


def plot_correlation_matrix(correlation_matrix, output_path=None):
    """
    Plot stock return correlation matrix.
    """
    plt.figure(figsize=(8, 6))
    plt.imshow(correlation_matrix, cmap="coolwarm", interpolation="nearest")
    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns,
        rotation=45
    )

    plt.yticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns
    )

    plt.title("Stock Return Correlation Matrix")
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, bbox_inches="tight")

    plt.show()