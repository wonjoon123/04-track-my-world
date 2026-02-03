"""
Verify that all components of Track My World are properly set up.
"""
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent))

def verify_setup():
    """Run verification checks for the application setup."""
    checks_passed = 0
    checks_total = 0

    print("🔍 Verifying Track My World Setup...\n")

    # Check 1: Config module
    checks_total += 1
    try:
        from config.settings import (
            YOUTUBE_API_KEY,
            PRODUCTIVE_CATEGORIES,
            ENTERTAINMENT_CATEGORIES,
            YOUTUBE_CATEGORY_MAPPING
        )
        print("✓ Config module loaded successfully")
        print(f"  - {len(PRODUCTIVE_CATEGORIES)} productive categories")
        print(f"  - {len(ENTERTAINMENT_CATEGORIES)} entertainment categories")
        print(f"  - {len(YOUTUBE_CATEGORY_MAPPING)} YouTube categories mapped")
        checks_passed += 1
    except Exception as e:
        print(f"✗ Config module failed: {e}")

    # Check 2: YouTube parser
    checks_total += 1
    try:
        from src.data_ingestion.youtube_parser import parse_youtube_history
        print("✓ YouTube parser module loaded")
        checks_passed += 1
    except Exception as e:
        print(f"✗ YouTube parser failed: {e}")

    # Check 3: YouTube API
    checks_total += 1
    try:
        from src.data_ingestion.youtube_api import enrich_watch_history, parse_duration
        print("✓ YouTube API module loaded")
        checks_passed += 1
    except Exception as e:
        print(f"✗ YouTube API module failed: {e}")

    # Check 4: Metrics calculation
    checks_total += 1
    try:
        from src.analysis.metrics import calculate_all_metrics, estimate_watch_time
        print("✓ Metrics module loaded")
        checks_passed += 1
    except Exception as e:
        print(f"✗ Metrics module failed: {e}")

    # Check 5: Visualization
    checks_total += 1
    try:
        from src.visualization.charts import (
            create_daily_trend_chart,
            create_category_pie_chart,
            create_retention_histogram
        )
        print("✓ Visualization module loaded")
        checks_passed += 1
    except Exception as e:
        print(f"✗ Visualization module failed: {e}")

    # Check 6: API key configuration
    checks_total += 1
    try:
        from config.settings import YOUTUBE_API_KEY
        if YOUTUBE_API_KEY and YOUTUBE_API_KEY != 'your_actual_api_key_here':
            print("✓ YouTube API key is configured")
            checks_passed += 1
        else:
            print("⚠ YouTube API key not configured (edit .env file)")
    except Exception as e:
        print(f"✗ API key check failed: {e}")

    # Summary
    print(f"\n{'='*50}")
    print(f"Checks passed: {checks_passed}/{checks_total}")

    if checks_passed == checks_total:
        print("✓ All systems ready! Run: streamlit run app.py")
        return 0
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    exit(verify_setup())
