import pandas as pd
from python.config import CSV_FILE_PATH
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT_DIR))

def inspect_dataset():
    print(f"Loading dataset from: {CSV_FILE_PATH}")
    if not CSV_FILE_PATH.exists():
        print(f"Error: File not found at {CSV_FILE_PATH}.")
        print("Please make sure diabetic_data.csv is inside data/raw/")
        return

    df = pd.read_csv(CSV_FILE_PATH)
    
    print("\n--- DATASET OVERVIEW ---")
    print(f"Total Rows: {df.shape[0]}")
    print(f"Total Columns: {df.shape[1]}")
    
    print("\n--- SAMPLE COLUMNS & DATA TYPES ---")
    print(df.dtypes.head(15))
    
    print("\n--- MISSING VALUE SUMMARY ('?' counts) ---")
    missing_counts = (df == '?').sum()
    missing_cols = missing_counts[missing_counts > 0]
    print(missing_cols)
    
    print("\n--- TARGET LABEL DISTRIBUTION ---")
    print(df['readmitted'].value_counts())

if __name__ == "__main__":
    inspect_dataset()