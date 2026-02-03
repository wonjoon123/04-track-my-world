"""
Track My World - Streamlit Dashboard
Analyze YouTube watch history and gain attention insights.
"""
import streamlit as st
import sys
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent))

from src.data_ingestion.youtube_parser import parse_youtube_history
from src.data_ingestion.youtube_api import enrich_watch_history
from src.analysis.metrics import calculate_all_metrics
from src.visualization.charts import (
    create_daily_trend_chart,
    create_category_pie_chart,
    create_retention_histogram
)
from config.settings import DEFAULT_DATE_RANGE_DAYS, MAX_FILE_SIZE_MB


# Page configuration
st.set_page_config(
    page_title="Track My World",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🌍 Track My World")
st.markdown("Understand where your attention goes")

# Sidebar
with st.sidebar:
    st.header("📁 Upload Data")

    uploaded_file = st.file_uploader(
        "Upload your YouTube watch history",
        type=['json'],
        help="Download your data from Google Takeout (YouTube > history > watch-history.json)"
    )

    st.markdown("---")

    st.header("📅 Date Range")
    date_range_option = st.radio(
        "Analyze videos from:",
        options=['Last 30 days', 'Last 90 days', 'Last 180 days', 'All time'],
        index=0
    )

    # Map selection to days
    date_range_mapping = {
        'Last 30 days': 30,
        'Last 90 days': 90,
        'Last 180 days': 180,
        'All time': None
    }
    days_back = date_range_mapping[date_range_option]

    st.markdown("---")

    st.header("ℹ️ How to Get Your Data")
    st.markdown("""
    1. Go to [Google Takeout](https://takeout.google.com/)
    2. Deselect all products
    3. Select only **YouTube** → **history**
    4. Click "Next step" and download
    5. Extract `watch-history.json` from the archive
    6. Upload it here!
    """)

    st.markdown("---")
    st.caption("Built with Streamlit • Privacy-first: No data stored")


# Main content
if uploaded_file is not None:
    # Validate file size
    file_size_mb = uploaded_file.size / (1024 * 1024)
    if file_size_mb > MAX_FILE_SIZE_MB:
        st.error(f"File too large ({file_size_mb:.1f}MB). Maximum size is {MAX_FILE_SIZE_MB}MB.")
        st.stop()

    try:
        with st.spinner("Analyzing your watch history..."):
            # Step 1: Parse watch history
            df = parse_youtube_history(uploaded_file, days_back=days_back)

            # Step 2: Enrich with YouTube API
            df = enrich_watch_history(df)

            # Step 3: Calculate metrics
            results = calculate_all_metrics(df)

        # Display insights banner
        st.info("💡 **Key Insights**")
        for insight in results['insights']:
            st.markdown(f"• {insight}")

        st.markdown("---")

        # Display overall metrics
        col_overall1, col_overall2, col_overall3, col_overall4 = st.columns(4)

        with col_overall1:
            st.metric(
                label="Total Videos",
                value=f"{results['total_videos']}"
            )

        with col_overall2:
            st.metric(
                label="Total Watch Time",
                value=f"{results['total_watch_time_hours']:.1f} hrs"
            )

        with col_overall3:
            st.metric(
                label="Concentration Score",
                value=f"{results['concentration_score']:.0f}%"
            )

        with col_overall4:
            st.metric(
                label="Dopamine Index",
                value=f"{results['dopamine_index']:.0f}"
            )

        st.markdown("---")

        # Shorts vs Long-form comparison
        st.subheader("📊 Shorts vs Long-form Breakdown")

        col_shorts, col_long = st.columns(2)

        # Shorts metrics
        with col_shorts:
            st.markdown("### 🔴 Shorts (<60s)")
            shorts = results['shorts_metrics']
            st.metric("Videos Watched", f"{shorts['count']:,}")
            st.metric("Watch Time", f"{shorts['watch_time_hours']:.1f} hrs")
            st.metric("Avg Retention", f"{shorts['mean_retention']*100:.0f}%")
            st.metric("Fully Watched", f"{shorts['fully_watched_count']:,} ({shorts['fully_watched_percentage']:.0f}%)")

        # Long-form metrics
        with col_long:
            st.markdown("### 🟢 Long-form (≥60s)")
            long = results['long_metrics']
            st.metric("Videos Watched", f"{long['count']:,}")
            st.metric("Watch Time", f"{long['watch_time_hours']:.1f} hrs")
            st.metric("Avg Retention", f"{long['mean_retention']*100:.0f}%")
            st.metric("Fully Watched", f"{long['fully_watched_count']:,} ({long['fully_watched_percentage']:.0f}%)")

        st.markdown("---")

        # Visualizations
        col_left, col_right = st.columns(2)

        with col_left:
            st.plotly_chart(
                create_daily_trend_chart(results['df_enriched']),
                use_container_width=True
            )

        with col_right:
            st.plotly_chart(
                create_category_pie_chart(results['df_enriched']),
                use_container_width=True
            )

        # Optional: Retention histogram
        with st.expander("📊 View Retention Rate Distribution"):
            st.plotly_chart(
                create_retention_histogram(results['df_enriched']),
                use_container_width=True
            )

        # Additional stats
        st.markdown("---")
        st.subheader("📈 Content Type Breakdown")

        col_a, col_b = st.columns(2)

        with col_a:
            st.metric("Productive Time", f"{results['productive_hours']:.1f} hrs")

        with col_b:
            st.metric("Entertainment Time", f"{results['entertainment_hours']:.1f} hrs")

    except ValueError as e:
        st.error(f"❌ Error: {str(e)}")
        st.info("Make sure you uploaded a valid watch-history.json file from Google Takeout.")

    except Exception as e:
        st.error(f"❌ Unexpected error: {str(e)}")
        st.info("Please check your file format and try again.")

else:
    # Welcome screen
    st.markdown("""
    ## Welcome! 👋

    **Track My World** helps you understand your digital attention patterns by analyzing your YouTube watch history.

    ### What you'll discover:
    - 📊 **Total watch time** and viewing patterns
    - 🎯 **Retention rate** - how much of each video you actually watch
    - 🧠 **Dopamine index** - measure of short-form content and video switching
    - 💡 **Concentration score** - productive vs entertainment balance

    ### Get started:
    1. Upload your YouTube watch history from Google Takeout (see sidebar for instructions)
    2. Select your preferred date range
    3. Get instant insights about your attention patterns!

    ---

    **Privacy First:** Your data is processed locally in your browser. Nothing is stored or sent to any server.
    """)
