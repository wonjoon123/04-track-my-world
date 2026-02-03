# Setup Guide for Track My World

## Step-by-Step Setup Instructions

### 1. Get a YouTube API Key

The app needs a YouTube Data API v3 key to enrich your watch history with video details (duration, category).

**Steps to get your API key:**

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the **YouTube Data API v3**:
   - Click "Enable APIs and Services"
   - Search for "YouTube Data API v3"
   - Click "Enable"
4. Create credentials:
   - Go to "Credentials" in the left sidebar
   - Click "Create Credentials" → "API Key"
   - Copy the generated API key
5. (Optional but recommended) Restrict the API key:
   - Click on the API key to edit it
   - Under "API restrictions", select "Restrict key"
   - Choose "YouTube Data API v3"
   - Save

**Important:** The free quota is 10,000 units/day, which is enough for ~500,000 videos. Each batch of 50 videos = 1 unit.

### 2. Configure the API Key

1. Open the `.env` file in the project root directory
2. Replace `your_actual_api_key_here` with your actual API key:
   ```
   YOUTUBE_API_KEY=AIzaSyC...your_actual_key_here
   ```
3. Save the file

**Security Note:** Never commit the `.env` file to Git. It's already listed in `.gitignore`.

### 3. Get Your YouTube Watch History

1. Go to [Google Takeout](https://takeout.google.com/)
2. Click "Deselect all" to uncheck everything
3. Scroll down and find **YouTube**
4. Check the YouTube box
5. Click "All YouTube data included" button
6. **Deselect everything except "history"**
7. Click "OK"
8. Click "Next step" at the bottom
9. Choose your export settings:
   - Delivery method: "Send download link via email" (recommended)
   - Frequency: "Export once"
   - File type: .zip or .tgz (either works)
   - File size: Choose based on your preference
10. Click "Create export"
11. Wait for the email (can take minutes to hours depending on data size)
12. Download the archive
13. Extract the archive
14. Find the file: `Takeout/YouTube and YouTube Music/history/watch-history.json`

### 4. Verify the Setup

Run the verification script to check that everything is configured correctly:

```bash
source .venv/bin/activate
python verify_setup.py
```

You should see:
```
✓ Config module loaded successfully
✓ YouTube parser module loaded
✓ YouTube API module loaded
✓ Metrics module loaded
✓ Visualization module loaded
✓ YouTube API key is configured

Checks passed: 6/6
✓ All systems ready! Run: streamlit run app.py
```

### 5. Run the Application

```bash
source .venv/bin/activate
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### 6. Upload and Analyze

1. Click "Browse files" in the sidebar
2. Select your `watch-history.json` file
3. Choose your date range (30 days recommended to start)
4. View your insights!

## Troubleshooting

### "YouTube API key not configured"
- Make sure you edited the `.env` file
- Check that there are no extra spaces around the API key
- Verify the key is valid in Google Cloud Console

### "YouTube API error: 403"
- Your API key may not have the YouTube Data API v3 enabled
- Check your quota limits in Google Cloud Console

### "Invalid JSON file"
- Make sure you uploaded the correct `watch-history.json` file
- Don't edit the file manually (Google Takeout format is specific)

### "No valid YouTube watch history entries found"
- Your watch history might be empty for the selected date range
- Try "All time" in the date range selector
- Check that your YouTube history is enabled in your Google account

### App doesn't start
- Make sure you activated the virtual environment: `source .venv/bin/activate`
- Verify all dependencies are installed: `pip install -r requirements.txt`

## Privacy & Security

- **API Key**: Stored locally in `.env` (never committed to Git)
- **Watch History**: Processed locally, not stored anywhere
- **YouTube API**: Only used to fetch video metadata (duration, category)
- **No tracking**: No analytics, cookies, or user tracking

## Next Steps

After you get the basic app running:
- Experiment with different date ranges
- Compare productive vs entertainment time
- Identify patterns in your viewing habits
- Consider setting goals based on your metrics

Enjoy tracking your digital attention! 🌍
