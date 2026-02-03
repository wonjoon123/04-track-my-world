# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Streamlit web application that analyzes YouTube watch history from Google Takeout to provide attention and concentration insights. The app calculates metrics like retention rate, dopamine index, and concentration score to help users understand their digital attention patterns.

## Development Environment

### Virtual Environment
- Python version: 3.13.3
- Virtual environment location: `.venv/`
- Activate the virtual environment:
  ```bash
  source .venv/bin/activate  # On macOS/Linux
  ```

### Dependencies
Core dependencies:
- streamlit==1.41.0
- pandas==2.2.3
- plotly==5.24.1
- google-api-python-client==2.154.0
- python-dotenv==1.0.1

Install dependencies: `pip install -r requirements.txt`

## Project Structure

```
04 track my world/
├── .env                           # YouTube API key configuration
├── .gitignore                     # Git ignore rules
├── requirements.txt               # Python dependencies
├── config/
│   └── settings.py               # Configuration & category mappings
├── src/
│   ├── data_ingestion/
│   │   ├── youtube_parser.py    # Parse watch-history.json
│   │   └── youtube_api.py       # Enrich with YouTube API
│   ├── analysis/
│   │   └── metrics.py           # Calculate attention metrics
│   └── visualization/
│       └── charts.py            # Generate Plotly charts
└── app.py                        # Main Streamlit application
```

## Common Commands

### Setup
1. Activate virtual environment: `source .venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Configure YouTube API key in `.env` file

### Running the Application
```bash
streamlit run app.py
```

### Testing
End-to-end testing requires:
- Valid watch-history.json from Google Takeout
- YouTube API key in .env file

## Architecture Notes

### Data Flow
1. **Ingestion**: Parse Google Takeout JSON → Extract video IDs and timestamps
2. **Enrichment**: Batch fetch video details from YouTube API (duration, category)
3. **Analysis**: Calculate watch time estimates, retention rates, and metrics
4. **Visualization**: Generate interactive Plotly charts

### Key Metrics
- **Watch Time Estimation**: Time between videos, capped at video duration
- **Retention Rate**: Estimated watch time / video duration
- **Dopamine Index**: Weighted score based on shorts % and video switching speed
- **Concentration Score**: Productive content time / total watch time

### Privacy
- No data persistence - all processing happens in-memory
- No data sent to external servers (except YouTube API for enrichment)
