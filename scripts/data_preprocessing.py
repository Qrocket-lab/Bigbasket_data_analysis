import pandas as pd
import numpy as np
import os

def load_and_clean_data(url):
    """Load and clean the BigBasket dataset"""
    print("Attempting to load dataset from URL...")
    try:
        df = pd.read_csv(url, engine='python')
        print("Dataset loaded successfully.")
    except Exception as e:
        print(f"Error: Could not load data from the URL. Details: {e}")
        return None
    
    # Data cleaning steps
    print("\nConverting price columns to numeric...")
    for col in ['sale_price', 'market_price']:
        df[col] = df[col].astype(str)
        df[col] = df[col].str.replace('[^0-9.]', '', regex=True)
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    if 'index' in df.columns:
        df = df.drop(columns=['index'])
        print("Dropped 'index' column.")
    
    print("Handling missing values...")
    for col in ['sale_price', 'market_price', 'rating']:
        if df[col].isnull().any():
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"Filled missing values in '{col}' with median: {median_val}")
    
    # Feature engineering
    print("Creating new features...")
    df['discount_amount'] = df['market_price'] - df['sale_price']
    df['discount_percentage'] = np.where(
        df['market_price'] > 0,
        (df['discount_amount'] / df['market_price']) * 100,
        0
    )
    df['discount_percentage'] = df['discount_percentage'].round(2)
    
    return df

def save_cleaned_data(df, output_path):
    """Save cleaned data to specified path"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to: {output_path}")

if __name__ == "__main__":
    url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQelVGcIlCruyGkgES5cW5NuBL697la3YYd96eJYzlfeGVqk9BYD0EV9Qo0zgehIyK9z3n18bcQzHiX/pub?gid=1194165268&single=true&output=csv'
    
    df_cleaned = load_and_clean_data(url)
    if df_cleaned is not None:
        save_cleaned_data(df_cleaned, 'data/processed/bigbasket_cleaned.csv')
        print(f"\nData preprocessing complete. Shape: {df_cleaned.shape}")
        print("\nSample of cleaned data:")
        print(df_cleaned.head())

