import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import io
import base64


def plot_price_with_signals(df: pd.DataFrame, positions: list) -> str:
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(df['Date'], df['Close'], label='Close Price', alpha=0.6)
    ax.plot(df['Date'], df['SMA_short'], label='SMA Short', linestyle='--')
    ax.plot(df['Date'], df['SMA_long'], label='SMA Long', linestyle='--')

    for action, date, shares, price in positions:
        if action == 'Buy':
            ax.scatter(date, price, marker='^', label='Buy', zorder=5)
        elif action == 'Sell':
            ax.scatter(date, price, marker='v', label='Sell', zorder=5)

    ax.set_title('Price with SMA Signals')
    ax.set_xlabel('Date')
    ax.set_ylabel('Price')
    ax.legend(loc='upper left')
    ax.grid(True)

    # Encode to base64
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    image_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return image_base64

def plot_portfolio_value(df: pd.DataFrame, portfolio_values: list) -> str:
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df['Date'][1:], portfolio_values, label='Portfolio Value')
    ax.set_title('Portfolio Value Over Time')
    ax.set_xlabel('Date')
    ax.set_ylabel('Portfolio Value')
    ax.grid(True)

    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    image_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return image_base64

def plot_drawdown(portfolio_values: list) -> str:
    pv_series = pd.Series(portfolio_values)
    rolling_max = pv_series.cummax()
    drawdown = (rolling_max - pv_series) / rolling_max

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(drawdown, label='Drawdown')
    ax.fill_between(drawdown.index, drawdown, alpha=0.3)
    ax.set_title('Drawdown Over Time')
    ax.set_xlabel('Time Index')
    ax.set_ylabel('Drawdown')
    ax.grid(True)

    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    image_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return image_base64
