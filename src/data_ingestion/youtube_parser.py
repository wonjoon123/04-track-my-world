"""
Parse YouTube watch history from Google Takeout.
"""
import json
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse, parse_qs
import pandas as pd


def parse_youtube_history(file, days_back=30):
    """
    Parse Google Takeout watch-history.json file.

    Args:
        file: File-like object containing JSON data
        days_back: Number of days to look back (None for all time)

    Returns:
        pd.DataFrame with columns: video_id, title, channel, timestamp
    """
    try:
        data = json.load(file)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON file: {e}")

    if not isinstance(data, list):
        raise ValueError("Expected JSON array in watch history file")

    # Calculate cutoff date (timezone-aware to match JSON timestamps)
    cutoff_date = None
    if days_back is not None:
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_back)

    records = []
    for entry in data:
        try:
            # Skip non-YouTube entries
            if entry.get('header') != 'YouTube':
                continue

            # Extract video URL
            title_url = entry.get('titleUrl', '')
            if 'youtube.com/watch' not in title_url:
                continue

            # Parse video ID from URL
            parsed_url = urlparse(title_url)
            query_params = parse_qs(parsed_url.query)
            video_id = query_params.get('v', [None])[0]

            if not video_id:
                continue

            # Parse timestamp
            time_str = entry.get('time')
            if not time_str:
                continue

            timestamp = datetime.fromisoformat(time_str.replace('Z', '+00:00'))

            # Apply date filter
            if cutoff_date and timestamp < cutoff_date:
                continue

            # Extract title (remove "Watched " prefix if present)
            title = entry.get('title', '')
            if title.startswith('Watched '):
                title = title[8:]

            # Extract channel from subtitles if available
            channel = None
            subtitles = entry.get('subtitles', [])
            if subtitles and len(subtitles) > 0:
                channel = subtitles[0].get('name', '')

            records.append({
                'video_id': video_id,
                'title': title,
                'channel': channel,
                'timestamp': timestamp
            })

        except Exception as e:
            # Skip malformed entries
            continue

    if not records:
        raise ValueError("No valid YouTube watch history entries found")

    df = pd.DataFrame(records)

    # Sort by timestamp
    df = df.sort_values('timestamp').reset_index(drop=True)

    return df
