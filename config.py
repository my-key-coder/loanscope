import os
from dotenv import load_dotenv

load_dotenv()

# Database config
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

# Paths
RAW_DATA_PATH = "data/raw/loan.csv"
PROCESSED_DATA_PATH = "data/processed/loan_cleaned.csv"

# Kaggle dataset
KAGGLE_DATASET = "adarshsng/lending-club-loan-data-csv"