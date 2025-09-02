import pandas as pd
import numpy as np

def backtest_sma_strategy(data, initial_cash=100000):
    df = data.copy()

    if isinstance(df.index, pd.MultiIndex):
        df.reset_index(inplace=True)

    df[['SMA_short', 'SMA_long']] = df[['SMA_short', 'SMA_long']].ffill()

    df['Signal'] = 0
    df.loc[df['SMA_short'] > df['SMA_long'], 'Signal'] = 1
    df.loc[df['SMA_short'] < df['SMA_long'], 'Signal'] = -1

    capital = initial_cash
    shares_held = 0
    positions = []
    trade_returns = []
    portfolio_values = []

    for i in range(1, len(df)):
        current_row = df.iloc[i]
        prev_row = df.iloc[i - 1]

        current_signal = int(current_row['Signal'].item())
        prev_signal = int(prev_row['Signal'].item())
        price = float(current_row['Close'].item())
        date = pd.to_datetime(current_row['Date'].item())

        portfolio_values.append(capital + shares_held * price)

        if current_signal == 1 and prev_signal != 1:
            shares_to_buy = int(capital // price)
            if shares_to_buy > 0:
                capital -= shares_to_buy * price
                shares_held += shares_to_buy
                positions.append(('Buy', date, shares_to_buy, price))

        elif current_signal == -1 and prev_signal != -1:
            if shares_held > 0:
                capital += shares_held * price
                positions.append(('Sell', date, shares_held, price))
                profit_pct = ((price - positions[-2][3]) / positions[-2][3]) * 100
                trade_returns.append(profit_pct)
                shares_held = 0

    final_price = float(df.iloc[-1]['Close'])
    final_capital = capital + (shares_held * final_price)

    returns = pd.Series(trade_returns)
    sharpe_ratio = round(returns.mean() / returns.std(), 2) if not returns.empty and returns.std() != 0 else 0
    win_trades = returns[returns > 0].count()
    loss_trades = returns[returns < 0].count()
    win_loss_ratio = round(win_trades / loss_trades, 2) if loss_trades != 0 else float('inf')
    avg_trade_return = round(returns.mean(), 2) if not returns.empty else 0

    pv_series = pd.Series(portfolio_values)
    rolling_max = pv_series.cummax()
    drawdown = np.where(rolling_max != 0, (rolling_max - pv_series) / rolling_max, 0)
    max_drawdown = np.max(drawdown)

    return final_capital, positions, sharpe_ratio, win_loss_ratio, avg_trade_return, max_drawdown, portfolio_values
