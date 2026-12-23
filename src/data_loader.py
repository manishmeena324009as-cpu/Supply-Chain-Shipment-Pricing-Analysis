import pandas as pd
import re
from src.config import DATA_RAW_PATH

def load_data():
    """
    Load the raw CSV file, clean column names, and perform initial checks.
    """
    # Read the file as text first to remove BOM manually
    with open(DATA_RAW_PATH, 'r', encoding='utf-8-sig') as f:
        content = f.read()
    
    # Remove BOM character (U+FEFF) from the beginning of the file
    if content.startswith('\ufeff'):
        content = content[1:]
    
    from io import StringIO
    df = pd.read_csv(StringIO(content))
    
    # Clean column names thoroughly:
    # 1. Strip whitespace
    # 2. Remove any remaining special characters or weird prefixes
    # 3. Convert to lowercase
    # 4. Replace spaces, slashes, parentheses, and other special characters with underscores
    df.columns = df.columns.str.strip()
    df.columns = df.columns.str.lower()
    df.columns = df.columns.str.replace(r'[^a-z0-9_]', '_', regex=True)
    df.columns = df.columns.str.replace(r'_+', '_', regex=True)
    df.columns = df.columns.str.strip('_')
    
    if df.columns[0] != 'id':
    
        for i, col in enumerate(df.columns):
            if 'id' in col.lower() or 'id' == col:
                df.columns = [col if i != 0 else 'id' for i, col in enumerate(df.columns)]
                break
        else:
            # If no 'id' found, just rename first column to 'id'
            df.columns = ['id'] + list(df.columns[1:])
    
    print(f" Data loaded successfully!")
    print(f"   -> Total records: {len(df)}")
    print(f"   -> Total columns: {len(df.columns)}")
    print("   -> Column names standardized.")
    
    return df

if __name__ == "__main__":
    df = load_data()
    print("\n First 5 rows:")
    print(df.head())
    print("\n Column names:")
    print(df.columns.tolist())