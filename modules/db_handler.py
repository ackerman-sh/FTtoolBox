import sqlite3
import json
import os
import pandas as pd

# Path to your database file (make sure to keep this flexible in your app's config)
DB_PATH = 'instance/data.db'

# Initialize database and create table if it doesn't exist or update the schema
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Check if the 'results' table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='results';")
    table_exists = cursor.fetchone()
    
    if not table_exists:
        # Create the table if it doesn't exist
        cursor.execute('''
            CREATE TABLE results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticker TEXT NOT NULL,
                start_date TEXT NOT NULL,
                end_date TEXT NOT NULL,
                initial_capital REAL NOT NULL,
                sma_short INTEGER NOT NULL,
                sma_long INTEGER NOT NULL,
                final_capital REAL,
                sharpe_ratio REAL,
                win_loss_ratio REAL,
                avg_trade_return REAL,
                max_drawdown REAL,
                plot_price TEXT,
                plot_portfolio TEXT,
                plot_drawdown TEXT
            )
        ''')
    else:
        # Check for missing columns and add them if necessary
        cursor.execute("PRAGMA table_info(results);")
        existing_columns = [column[1] for column in cursor.fetchall()]

        # Columns that should exist
        required_columns = [
            'ticker', 'start_date', 'end_date', 'initial_capital', 'sma_short', 'sma_long', 'final_capital', 
            'sharpe_ratio', 'win_loss_ratio', 'avg_trade_return', 'max_drawdown', 'plot_price', 
            'plot_portfolio', 'plot_drawdown'
        ]

        # Adding missing columns
        for column in required_columns:
            if column not in existing_columns:
                cursor.execute(f'ALTER TABLE results ADD COLUMN {column} TEXT')

    conn.commit()
    conn.close()

# Save results to the database (updating row with id=1)
def save_results(data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Assign the variables first using data.get to safely retrieve values
    ticker = data.get('ticker')
    start_date = data.get('start_date')
    end_date = data.get('end_date')
    initial_capital = data.get('initial_capital')
    sma_short = data.get('sma_short')
    sma_long = data.get('sma_long')
    final_capital = data.get('final_capital', None)
    sharpe_ratio = data.get('sharpe_ratio', None)
    win_loss_ratio = data.get('win_loss_ratio', None)
    avg_trade_return = data.get('avg_trade_return', None)
    max_drawdown = data.get('max_drawdown', None)
    plot_price = data.get('plot_price', None)  # base64 plot_price
    plot_portfolio = data.get('plot_portfolio', None)  # base64 plot_portfolio
    plot_drawdown = data.get('plot_drawdown', None)  # base64 plot_drawdown

    # Now insert into the database
    cursor.execute('''
        INSERT OR REPLACE INTO results (ticker, start_date, end_date, initial_capital, sma_short, sma_long, 
                                       final_capital, sharpe_ratio, win_loss_ratio, avg_trade_return, 
                                       max_drawdown, plot_price, plot_portfolio, plot_drawdown)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        ticker,
        start_date,
        end_date,
        initial_capital,
        sma_short,
        sma_long,
        final_capital,
        sharpe_ratio,
        win_loss_ratio,
        avg_trade_return,
        max_drawdown,
        plot_price,
        plot_portfolio,
        plot_drawdown
    ))

    print("Data Saved to DATABASE SucessFully")
    conn.commit()
    conn.close()