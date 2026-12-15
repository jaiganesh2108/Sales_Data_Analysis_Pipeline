import pandas as pd
from pathlib import Path

def extract_data():

    file_path = ( Path(__file__).resolve().parents[1] / 'data' / 'sales.csv' ) 
    df = pd.read_csv(file_path)

    print("CSV file extracted successfully!")
    print("Records extracted:", len(df))

    return df