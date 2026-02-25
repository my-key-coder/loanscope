import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

"""
load.py - Load cleaned data into PostgreSQL
"""

import pandas as pd
from sqlalchemy import create_engine, text
from config import DB_CONFIG, PROCESSED_DATA_PATH


def create_db_engine():
    """Create SQLAlchemy engine for PostgreSQL"""
    connection_string = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    engine = create_engine(connection_string)
    return engine


def load_cleaned_data():
    """Load the cleaned CSV"""
    print("📂 Loading cleaned data...")
    df = pd.read_csv(PROCESSED_DATA_PATH, low_memory=False)
    print(f"   Loaded: {df.shape[0]:,} rows × {df.shape[1]} columns\n")
    return df


def create_table_schema(engine):
    """Create the loans table with proper schema"""
    print("🗄️  Creating table schema...")
    
    schema = """
    DROP TABLE IF EXISTS loans CASCADE;
    
    CREATE TABLE loans (
        loan_amnt FLOAT,
        funded_amnt FLOAT,
        term VARCHAR(20),
        int_rate FLOAT,
        installment FLOAT,
        grade VARCHAR(5),
        sub_grade VARCHAR(5),
        emp_length VARCHAR(20),
        home_ownership VARCHAR(20),
        annual_inc FLOAT,
        verification_status VARCHAR(50),
        issue_d DATE,
        loan_status VARCHAR(50),
        purpose VARCHAR(50),
        dti FLOAT,
        delinq_2yrs FLOAT,
        inq_last_6mths FLOAT,
        open_acc FLOAT,
        pub_rec FLOAT,
        revol_bal FLOAT,
        revol_util FLOAT,
        total_acc FLOAT,
        initial_list_status VARCHAR(5),
        last_pymnt_d DATE,
        last_pymnt_amnt FLOAT,
        last_credit_pull_d DATE,
        collections_12_mths_ex_med FLOAT,
        application_type VARCHAR(50),
        acc_now_delinq FLOAT,
        tot_coll_amt FLOAT,
        tot_cur_bal FLOAT,
        total_rev_hi_lim FLOAT,
        is_default INT,
        dti_bucket VARCHAR(20),
        income_bucket VARCHAR(20),
        loan_size VARCHAR(20),
        int_rate_bucket VARCHAR(20),
        credit_util_ratio FLOAT,
        payment_to_income FLOAT
    );
    """
    
    with engine.connect() as conn:
        conn.execute(text(schema))
        conn.commit()
    
    print("   ✅ Table created successfully!\n")


def load_data_to_postgres(df, engine):
    """Load DataFrame into PostgreSQL"""
    print("📤 Loading data into PostgreSQL...")
    print(f"   This may take 2-3 minutes for {len(df):,} rows...\n")
    
    # Convert date columns to proper format
    date_cols = ['issue_d', 'last_pymnt_d', 'last_credit_pull_d']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    # Load to PostgreSQL
    df.to_sql(
        'loans',
        engine,
        if_exists='replace',
        index=False,
        chunksize=10000,
        method='multi'
    )
    
    print("   ✅ Data loaded successfully!\n")


def verify_load(engine):
    """Verify the data was loaded correctly"""
    print("🔍 Verifying data load...")
    
    with engine.connect() as conn:
        # Count rows
        result = conn.execute(text("SELECT COUNT(*) FROM loans"))
        row_count = result.fetchone()[0]
        
        # Get sample
        result = conn.execute(text("SELECT * FROM loans LIMIT 5"))
        sample = result.fetchall()
        
        print(f"   ✅ Rows in database: {row_count:,}")
        print(f"   ✅ Sample loaded successfully\n")


def create_indexes(engine):
    """Create indexes for faster queries"""
    print("⚡ Creating indexes for performance...")
    
    indexes = [
        "CREATE INDEX idx_grade ON loans(grade);",
        "CREATE INDEX idx_loan_status ON loans(loan_status);",
        "CREATE INDEX idx_purpose ON loans(purpose);",
        "CREATE INDEX idx_default ON loans(is_default);",
        "CREATE INDEX idx_issue_date ON loans(issue_d);",
    ]
    
    with engine.connect() as conn:
        for idx in indexes:
            conn.execute(text(idx))
        conn.commit()
    
    print(f"   ✅ Created {len(indexes)} indexes\n")


def main():
    """Main loading pipeline"""
    print("\n" + "="*60)
    print("📦 LOANSCOPE - DATA LOADING")
    print("="*60 + "\n")
    
    try:
        # Create database connection
        engine = create_db_engine()
        print("✅ Connected to PostgreSQL\n")
        
        # Load cleaned data
        df = load_cleaned_data()
        
        # Create table schema
        create_table_schema(engine)
        
        # Load data
        load_data_to_postgres(df, engine)
        
        # Verify
        verify_load(engine)
        
        # Create indexes
        create_indexes(engine)
        
        print("="*60)
        print("✅ LOADING COMPLETE!")
        print("="*60)
        print("\n💡 Next steps:")
        print("   1. Open pgAdmin and check the 'loans' table")
        print("   2. Run SQL queries from sql/queries.sql")
        print("   3. Start your EDA in notebooks/eda.ipynb\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("   Check your database connection in .env file\n")


if __name__ == "__main__":
    main()