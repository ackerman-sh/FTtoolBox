import yfinance as yf
import pandas as pd
from datetime import datetime

def fetch_data(ticker, start_date, end_date):

    # Fetch data using yfinance
    stock_data = yf.download(ticker, start=start_date, end=end_date, progress=False)

    # Ensure that the data is in proper order
    stock_data.reset_index(inplace=True)
    
    # Make sure the data columns are in the correct format
    stock_data['Date'] = pd.to_datetime(stock_data['Date'])
    
    return stock_data

# Example usage (for testing)
if __name__ == "__main__":
    ticker = "AAPL"  # Example: Apple Inc.
    start_date = "2023-01-01"
    end_date = "2023-12-31"
    
    # Fetch the data
    data = fetch_data(ticker, start_date, end_date)
    
    # Print the first few rows of the data
    print(data.head())
