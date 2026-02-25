"""
LoanScope - Main Pipeline Runner
================================
Orchestrates the complete ETL pipeline from data extraction to database loading.

Usage:
    python main.py              # Run full pipeline
    python main.py --extract    # Extract only
    python main.py --transform  # Transform only
    python main.py --load       # Load only
"""

import sys
import os
import argparse
from datetime import datetime

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pipeline.extract import main as extract_main
from pipeline.transform import main as transform_main
from pipeline.load import main as load_main


def print_banner():
    """Print project banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║              🏦 LOANSCOPE DATA PIPELINE 🏦               ║
    ║                                                          ║
    ║         Credit Risk & Loan Performance Analysis         ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """
    print(banner)
    print(f"    Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("    " + "="*58 + "\n")


def run_full_pipeline():
    """Run complete ETL pipeline"""
    print("🚀 Starting Full Pipeline...\n")
    
    # Phase 1: Extract
    print("📥 PHASE 1: DATA EXTRACTION")
    print("-" * 60)
    try:
        df_raw = extract_main()
        if df_raw is None:
            print("\n❌ Extraction failed. Aborting pipeline.")
            return False
        print("\n✅ Extraction complete!\n")
    except Exception as e:
        print(f"\n❌ Extraction failed with error: {e}")
        return False
    
    # Phase 2: Transform
    print("\n📊 PHASE 2: DATA TRANSFORMATION")
    print("-" * 60)
    try:
        df_clean = transform_main()
        if df_clean is None:
            print("\n❌ Transformation failed. Aborting pipeline.")
            return False
        print("\n✅ Transformation complete!\n")
    except Exception as e:
        print(f"\n❌ Transformation failed with error: {e}")
        return False
    
    # Phase 3: Load
    print("\n💾 PHASE 3: DATABASE LOADING")
    print("-" * 60)
    try:
        load_main()
        print("\n✅ Loading complete!\n")
    except Exception as e:
        print(f"\n❌ Loading failed with error: {e}")
        return False
    
    return True


def main():
    """Main entry point with CLI arguments"""
    parser = argparse.ArgumentParser(
        description='LoanScope ETL Pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                 Run full pipeline
  python main.py --extract       Extract data only
  python main.py --transform     Transform data only
  python main.py --load          Load to database only
        """
    )
    
    parser.add_argument('--extract', action='store_true', 
                       help='Run extraction phase only')
    parser.add_argument('--transform', action='store_true',
                       help='Run transformation phase only')
    parser.add_argument('--load', action='store_true',
                       help='Run loading phase only')
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Determine what to run
    if args.extract:
        print("📥 Running EXTRACTION only...\n")
        extract_main()
        
    elif args.transform:
        print("📊 Running TRANSFORMATION only...\n")
        transform_main()
        
    elif args.load:
        print("💾 Running LOADING only...\n")
        load_main()
        
    else:
        # Run full pipeline
        success = run_full_pipeline()
        
        if success:
            print("\n" + "="*60)
            print("✅ PIPELINE COMPLETED SUCCESSFULLY!")
            print("="*60)
            print("\n📊 Next Steps:")
            print("   1. Verify data in PostgreSQL: psql -U postgres -d loanscope")
            print("   2. Run SQL queries: sql/queries.sql")
            print("   3. Open Jupyter notebook: jupyter notebook")
            print("   4. View Power BI dashboard: dashboard/loanscope_dashboard.pbix")
            print(f"\n    Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        else:
            print("\n" + "="*60)
            print("❌ PIPELINE FAILED")
            print("="*60)
            print("   Check error messages above for details.\n")
            sys.exit(1)


if __name__ == "__main__":
    main()