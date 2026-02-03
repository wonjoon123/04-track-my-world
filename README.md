# Track My World 🌍

Understand where your attention goes by analyzing your YouTube watch history.

## Features

- **Watch Time Analysis**: See how much time you spend watching videos
- **Retention Insights**: Discover how much of each video you actually watch
- **Dopamine Index**: Measure short-form content consumption and video switching patterns
- **Concentration Score**: Track productive vs entertainment content balance
- **Interactive Visualizations**: Daily trends, category breakdowns, and retention distributions

## Quick Start

### Prerequisites

- Python 3.13
- YouTube Data API v3 key ([Get one here](https://console.cloud.google.com/apis/credentials))
- Your YouTube watch history from [Google Takeout](https://takeout.google.com/)

### Installation

1. Clone the repository and navigate to the project directory

2. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure your YouTube API key:
   - Open `.env` file
   - Replace `your_actual_api_key_here` with your actual API key

### Getting Your YouTube Watch History

1. Go to [Google Takeout](https://takeout.google.com/)
2. Click "Deselect all"
3. Scroll down and select only **YouTube**
4. Click "All YouTube data included" and deselect all except **history**
5. Click "Next step" → Choose export settings → "Create export"
6. Wait for the email notification
7. Download the archive and extract `watch-history.json`

### Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Upload your `watch-history.json` file using the sidebar uploader
2. Select your preferred date range (30 days, 90 days, 180 days, or All time)
3. View your insights and metrics instantly!

## Privacy

- **No data storage**: All processing happens in-memory during your session
- **Local processing**: Your watch history never leaves your computer (except for YouTube API enrichment)
- **No tracking**: No analytics, no cookies, no user tracking

## Metrics Explained

### Retention Rate
The percentage of each video you actually watched, estimated by time until the next video.

### Dopamine Index (0-100)
A weighted score combining:
- Short-form video percentage (60% weight)
- Video switching speed (40% weight)

**Interpretation:**
- 0-40: Healthy attention control
- 40-60: Moderate stimulation
- 60-100: High rapid switching

### Concentration Score
Percentage of watch time spent on productive content (Education, Science & Technology, News, etc.) vs entertainment.

## Troubleshooting

### "YouTube API key not configured"
Make sure you've added your API key to the `.env` file.

### "Invalid JSON file"
Ensure you uploaded the correct `watch-history.json` file from Google Takeout.

### "No valid YouTube watch history entries found"
Try selecting a wider date range or check if your watch history contains YouTube videos.

## License

MIT License

## Contributing

Contributions welcome! Please feel free to submit issues or pull requests.
