import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


"""
extract.py - Download and load the LendingClub dataset from Kaggle
"""

import os
import subprocess
import pandas as pd
from config import KAGGLE_DATASET, RAW_DATA_PATH


def download_dataset():
    """Download dataset from Kaggle using Kaggle API"""
    print("🔽 Downloading dataset from Kaggle...")
    
    # Create raw data directory if it doesn't exist
    os.makedirs(os.path.dirname(RAW_DATA_PATH), exist_ok=True)
    
    try:
        # Download using Kaggle CLI
        subprocess.run([
            "kaggle", "datasets", "download", 
            "-d", KAGGLE_DATASET,
            "-p", "data/raw/",
            "--unzip"
        ], check=True)
        
        print("✅ Dataset downloaded successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error downloading dataset: {e}")
        return False
    except FileNotFoundError:
        print("❌ Kaggle CLI not found. Make sure you installed it and configured kaggle.json")
        return False


def load_raw_data():
    """Load the raw CSV into a Pandas DataFrame"""
    print(f"📂 Loading data from {RAW_DATA_PATH}...")
    
    try:
        df = pd.read_csv(RAW_DATA_PATH, low_memory=False)
        print(f"✅ Data loaded successfully!")
        print(f"   Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
        print(f"   Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        
        return df
        
    except FileNotFoundError:
        print(f"❌ File not found: {RAW_DATA_PATH}")
        print("   Run download_dataset() first.")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return None


def get_data_overview(df):
    """Print basic info about the dataset"""
    if df is None:
        print("❌ No data to analyze")
        return
    
    print("\n" + "="*60)
    print("📊 DATASET OVERVIEW")
    print("="*60)
    
    print(f"\n📏 Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    
    print(f"\n🔢 Data Types:")
    print(df.dtypes.value_counts())
    
    print(f"\n❓ Missing Values:")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    missing_summary = pd.DataFrame({
        'Missing': missing[missing > 0],
        'Percentage': missing_pct[missing > 0]
    }).sort_values('Percentage', ascending=False).head(10)
    
    if len(missing_summary) > 0:
        print(missing_summary)
    else:
        print("   No missing values!")
    
    print(f"\n📋 Sample Columns:")
    print(df.columns.tolist()[:20])
    if len(df.columns) > 20:
        print(f"   ... and {len(df.columns) - 20} more columns")
    
    print("\n" + "="*60)


def main():
    """Main extraction pipeline"""
    print("\n" + "="*60)
    print("🏦 LOANSCOPE - DATA EXTRACTION")
    print("="*60 + "\n")
    
    # Step 1: Download dataset
    success = download_dataset()
    
    if not success:
        print("\n❌ Extraction failed. Check errors above.")
        return None
    
    # Step 2: Load into DataFrame
    df = load_raw_data()
    
    if df is None:
        print("\n❌ Could not load data.")
        return None
    
    # Step 3: Show overview
    get_data_overview(df)
    
    print("\n✅ Extraction complete! Data ready for transformation.")
    print(f"   Next step: Run transform.py to clean the data\n")
    
    return df


if __name__ == "__main__":
    df = main()