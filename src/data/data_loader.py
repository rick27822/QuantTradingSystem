import pandas as pd
import numpy as np

from data.market_data import MarketData
    
def load_csv(file_path):
    return pd.read_csv(file_path)

def clean_data(df):
    df = df.dropna()
    return df

def get_statistics(df):
    return df.describe()

def calculate_returns(df):
    df['Return'] = df['Close'].pct_change()
    return df

def calculate_volatility(df):
    return np.std(df['Return'].dropna())

def convert_to_market_data(df):
    market_data_list = []
    for _,row in df.iterrows():
        data = MarketData(
            row['Timestamp'],
            row['Open'],
            row['High'],
            row['Low'],
            row['Close'],
            row['Volume']
        )
        market_data_list.append(data)
    return market_data_list

def main():
    file_path = 'data/raw/first_virtualdata.csv'
    df = load_csv(file_path)
    df = clean_data(df)
    df = calculate_returns(df)
    volatility = calculate_volatility(df)
    print(f"Volatility: {volatility}")
    stats = get_statistics(df)
    print(stats)

if __name__ == "__main__":
    main()