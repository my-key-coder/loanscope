import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

"""
transform.py - Clean and transform the LendingClub dataset
"""

import pandas as pd
import numpy as np
from config import RAW_DATA_PATH, PROCESSED_DATA_PATH


def load_raw_data():
    """Load the raw CSV"""
    print("📂 Loading raw data...")
    df = pd.read_csv(RAW_DATA_PATH, low_memory=False)
    print(f"   Loaded: {df.shape[0]:,} rows × {df.shape[1]} columns\n")
    return df


def remove_useless_columns(df):
    """Remove columns with >50% missing or irrelevant for analysis"""
    print("🗑️  Removing useless columns...")
    
    initial_cols = df.shape[1]
    
    # Calculate missing percentage
    missing_pct = (df.isnull().sum() / len(df)) * 100
    
    # Drop columns with >50% missing
    cols_to_drop = missing_pct[missing_pct > 50].index.tolist()
    
    # Also drop these known useless columns
    always_drop = [
        'id', 'member_id', 'url', 'desc', 'title', 
        'zip_code', 'addr_state',  # too granular for now
        'emp_title',  # too messy
        'earliest_cr_line',  # redundant with credit history length
    ]
    
    cols_to_drop = list(set(cols_to_drop + always_drop))
    
    # Drop the columns that exist
    cols_to_drop = [col for col in cols_to_drop if col in df.columns]
    df = df.drop(columns=cols_to_drop)
    
    print(f"   Dropped {len(cols_to_drop)} columns")
    print(f"   Remaining: {df.shape[1]} columns\n")
    
    return df


def filter_mature_loans(df):
    """Keep only loans that have reached maturity (fully paid or charged off)"""
    print("🎯 Filtering to mature loans only...")
    
    initial_count = len(df)
    
    # Keep only fully paid or charged off
    if 'loan_status' in df.columns:
        df = df[df['loan_status'].isin(['Fully Paid', 'Charged Off'])]
    
    print(f"   Kept {len(df):,} out of {initial_count:,} loans ({len(df)/initial_count*100:.1f}%)")
    print(f"   Dropped {initial_count - len(df):,} immature/current loans\n")
    
    return df


def create_target_variable(df):
    """Create binary target: 1 = Default (Charged Off), 0 = Paid"""
    print("🎯 Creating target variable...")
    
    if 'loan_status' in df.columns:
        df['is_default'] = (df['loan_status'] == 'Charged Off').astype(int)
        
        default_rate = df['is_default'].mean() * 100
        print(f"   Default rate: {default_rate:.2f}%\n")
    
    return df


def handle_missing_values(df):
    """Strategic handling of missing values"""
    print("🔧 Handling missing values...")
    
    # Numeric columns: fill with median
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df[col].median())
    
    # Categorical columns: fill with 'Unknown'
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna('Unknown')
    
    remaining_missing = df.isnull().sum().sum()
    print(f"   Remaining missing values: {remaining_missing}\n")
    
    return df


def engineer_features(df):
    """Create new useful features"""
    print("⚙️  Engineering new features...")
    
    features_created = []
    
    # 1. DTI buckets
    if 'dti' in df.columns:
        df['dti_bucket'] = pd.cut(
            df['dti'], 
            bins=[0, 10, 20, 30, 40, 100],
            labels=['0-10%', '10-20%', '20-30%', '30-40%', '40%+']
        )
        features_created.append('dti_bucket')
    
    # 2. Income buckets
    if 'annual_inc' in df.columns:
        df['income_bucket'] = pd.cut(
            df['annual_inc'],
            bins=[0, 50000, 75000, 100000, 150000, np.inf],
            labels=['<50K', '50-75K', '75-100K', '100-150K', '150K+']
        )
        features_created.append('income_bucket')
    
    # 3. Loan amount buckets
    if 'loan_amnt' in df.columns:
        df['loan_size'] = pd.cut(
            df['loan_amnt'],
            bins=[0, 10000, 20000, 30000, np.inf],
            labels=['Small', 'Medium', 'Large', 'X-Large']
        )
        features_created.append('loan_size')
    
    # 4. Interest rate buckets
    if 'int_rate' in df.columns:
        df['int_rate_bucket'] = pd.cut(
            df['int_rate'],
            bins=[0, 8, 12, 16, 100],
            labels=['Low', 'Medium', 'High', 'Very High']
        )
        features_created.append('int_rate_bucket')
    
    # 5. Credit utilization ratio
    if 'revol_bal' in df.columns and 'revol_util' in df.columns:
        df['credit_util_ratio'] = df['revol_util'] / 100
        features_created.append('credit_util_ratio')
    
    # 6. Payment to income ratio
    if 'installment' in df.columns and 'annual_inc' in df.columns:
        df['payment_to_income'] = (df['installment'] * 12) / df['annual_inc']
        features_created.append('payment_to_income')
    
    print(f"   Created {len(features_created)} new features:")
    for feat in features_created:
        print(f"      • {feat}")
    print()
    
    return df


def clean_data_types(df):
    """Fix data types for better storage and analysis"""
    print("🔄 Cleaning data types...")
    
    # Convert percentages stored as strings to floats
    percentage_cols = ['int_rate', 'revol_util']
    for col in percentage_cols:
        if col in df.columns and df[col].dtype == 'object':
            df[col] = df[col].str.rstrip('%').astype('float')
    
    # Convert dates
    date_cols = ['issue_d', 'last_pymnt_d', 'next_pymnt_d', 'last_credit_pull_d']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    print(f"   Data types cleaned\n")
    
    return df


def get_transformation_summary(df_before, df_after):
    """Print summary of transformation"""
    print("\n" + "="*60)
    print("📊 TRANSFORMATION SUMMARY")
    print("="*60)
    
    print(f"\n📏 Shape Changes:")
    print(f"   Before: {df_before.shape[0]:,} rows × {df_before.shape[1]} columns")
    print(f"   After:  {df_after.shape[0]:,} rows × {df_after.shape[1]} columns")
    print(f"   Rows dropped: {df_before.shape[0] - df_after.shape[0]:,}")
    print(f"   Columns changed: {df_before.shape[1]} → {df_after.shape[1]}")
    
    print(f"\n💾 Memory Usage:")
    before_mem = df_before.memory_usage(deep=True).sum() / 1024**2
    after_mem = df_after.memory_usage(deep=True).sum() / 1024**2
    print(f"   Before: {before_mem:.2f} MB")
    print(f"   After:  {after_mem:.2f} MB")
    print(f"   Saved:  {before_mem - after_mem:.2f} MB ({(1 - after_mem/before_mem)*100:.1f}% reduction)")
    
    if 'default' in df_after.columns:
        print(f"\n🎯 Target Variable:")
        print(f"   Default rate: {df_after['is_default'].mean()*100:.2f}%")
        print(f"   Defaults: {df_after['is_default'].sum():,}")
        print(f"   Paid: {(1 - df_after['is_default']).sum():,}")
    
    print("\n" + "="*60)


def save_cleaned_data(df):
    """Save the cleaned dataset"""
    print(f"\n💾 Saving cleaned data to {PROCESSED_DATA_PATH}...")
    
    os.makedirs(os.path.dirname(PROCESSED_DATA_PATH), exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)
    
    print(f"✅ Saved successfully!\n")


def main():
    """Main transformation pipeline"""
    print("\n" + "="*60)
    print("🧹 LOANSCOPE - DATA TRANSFORMATION")
    print("="*60 + "\n")
    
    # Load raw data
    df = load_raw_data()
    df_before = df.copy()
    
    # Step 1: Remove useless columns
    df = remove_useless_columns(df)
    
    # Step 2: Filter to mature loans only
    df = filter_mature_loans(df)
    
    # Step 3: Create target variable
    df = create_target_variable(df)
    
    # Step 4: Clean data types
    df = clean_data_types(df)
    
    # Step 5: Handle missing values
    df = handle_missing_values(df)
    
    # Step 6: Engineer features
    df = engineer_features(df)
    
    # Show summary
    get_transformation_summary(df_before, df)
    
    # Save cleaned data
    save_cleaned_data(df)
    
    print("✅ Transformation complete!")
    print(f"   Next step: Run SQL queries or start EDA\n")
    
    return df


if __name__ == "__main__":
    df = main()