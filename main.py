import traceback
from modules.data_fetcher import fetch_data
from modules.sma_strategy import calculate_sma_signals
from modules.backtest import backtest_sma_strategy
from modules.plot_results import (
    plot_price_with_signals,
    plot_portfolio_value,
    plot_drawdown
)

def run_backtest_pipeline(symbol, start_date, end_date, initial_cash=100000, short_window=2, long_window=5):
    try:
        # Fetch and prepare data
        df = fetch_data(symbol, start_date, end_date)
        if df is None or df.empty:
            raise ValueError("Fetched data is empty or None.")

        # Calculate SMA signals
        df = calculate_sma_signals(df, short_window=short_window, long_window=long_window)

        # Run backtest
        final_capital, positions, sharpe_ratio, win_loss_ratio, avg_trade_return, max_drawdown, portfolio_values = backtest_sma_strategy(df, initial_cash=initial_cash)

        # Generate plots
        plot_price = plot_price_with_signals(df, positions)
        portfolio_plot = plot_portfolio_value(df, portfolio_values)
        drawdown_plot = plot_drawdown(portfolio_values)

        # Structure the results
        results = {
            "final_capital": final_capital,
            "sharpe_ratio": sharpe_ratio,
            "win_loss_ratio": win_loss_ratio,
            "avg_trade_return": round(avg_trade_return, 2),
            "max_drawdown": round(max_drawdown * 100, 2),
            "positions": positions,
            "plot_price": plot_price,
            "plot_portfolio": portfolio_plot,
            "plot_drawdown": drawdown_plot
        }

        return {"success": True, "results": results}

    except Exception as e:
        error_msg = f"Error during backtest: {str(e)}"
        traceback_msg = traceback.format_exc()
        print(error_msg)
        print(traceback_msg)
        return {
            "success": False,
            "error": error_msg,
            "trace": traceback_msg
        }
