import pandas as pd
import json
from pathlib import Path

def load_data(path="../data/EURUSD_1H.csv"):
    df = pd.read_csv(path)

    # Ensure correct column names
    df.columns = [col.capitalize() for col in df.columns]

    return df

def load_symbols_data():
    BASE_DIR = Path(__file__).resolve().parent.parent
    file_path = BASE_DIR / "data" / "SYMBOLS.json"
    with open(file_path, "r") as file:
        data = json.load(file)

    return data

def load_symbol_data(symbol):
    data = load_symbols_data()
    return data[symbol]