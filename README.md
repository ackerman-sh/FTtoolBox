# FTtoolBox

## Introduction

**FTtoolBox** is a web-based **financial trading toolbox** built with **Flask, Pandas, and Matplotlib**.  
It enables users to **backtest trading strategies** on historical stock data, primarily the **Simple Moving Average (SMA) crossover strategy**, and provides detailed **performance metrics and visualizations**.  

The project helps traders, analysts, and learners **validate strategies before applying them in live markets**, reducing financial risk while offering clear insights into strategy performance.

---

## Features

- **Backtesting with Historical Data**
  - Test SMA crossover strategies on stock data.
  - Simulate buy/sell signals and track portfolio performance.

- **Performance Metrics**
  - Final capital
  - Sharpe Ratio
  - Win/Loss Ratio
  - Average trade return
  - Maximum Drawdown

- **Visualizations**
  - Stock price with buy/sell signals
  - Portfolio value over time
  - Drawdown chart

- **User Interaction**
  - Input stock ticker, date range, SMA window sizes, and initial capital.
  - Interactive results page with charts and metrics.

- **Data Persistence**
  - Results stored in SQLite database (`instance/data.db`) for later analysis.

---

## Requirements

- **Python 3.10+**
- **Flask**
- **Pandas**
- **Matplotlib**
- **SQLite**

Dependencies are listed in `requirements.txt`.

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/ackerman-sh/FTtoolBox.git
cd FTtoolBox
```

### 2. Create Virtual Environment
```bash
python3 -m venv env
source env/bin/activate   # Linux/macOS
env\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
The project uses SQLite located in:
```
instance/data.db
```
If not present, it will be auto-created by `db_handler.py`.

---

## Running the Project
Start the Flask app:
```bash
python app.py
```
or
```bash
flask run
```

Open in your browser:
[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## Usage
- Enter parameters:
  - Stock ticker (e.g., AAPL, TSLA)
  - Start & end dates
  - Initial capital
  - Short/long SMA windows
- Run backtest.
- View:
  - Buy/sell signals on price chart
  - Portfolio value curve
  - Drawdown visualization
  - Key financial metrics
- Results are stored in the database for later retrieval.

---

## Project Structure
```
FTtoolBox/
├── app.py                # Flask application entry point
├── main.py               # Alternate entry / app runner
├── requirements.txt      # Python dependencies
├── symbols.json          # Stock ticker config
├── instance/
│   └── data.db           # SQLite database (auto-created if missing)
├── modules/              # Core logic modules
│   ├── backtest.py       # Backtesting engine
│   ├── data_fetcher.py   # Fetch stock data
│   ├── db_handler.py     # Database operations
│   ├── plot_results.py   # Matplotlib charts
│   └── sma_strategy.py   # SMA crossover strategy logic
├── templates/            # HTML templates
│   ├── index.html        # Input form
│   └── results.html      # Results dashboard
└── Final_Documet(FT-BOX).docx   # Documentation
```

---

## Future Enhancements
- Support for multiple strategies beyond SMA crossover.
- REST API for mobile/desktop integration.
- Interactive charts with Plotly/Dash.
- Multi-asset portfolio backtesting.

⚡ **Author**: ackerman-sh
