"""
Enrich video data using YouTube Data API v3.
"""
import re
import pandas as pd
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from config.settings import (
    YOUTUBE_API_KEY,
    YOUTUBE_CATEGORY_MAPPING,
    SHORT_FORM_DURATION_SECONDS
)


def parse_duration(duration_str):
    """
    Parse ISO 8601 duration string to seconds.

    Args:
        duration_str: ISO 8601 duration (e.g., "PT4M13S")

    Returns:
        int: Duration in seconds
    """
    pattern = re.compile(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?')
    match = pattern.match(duration_str)

    if not match:
        return 0

    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)

    return hours * 3600 + minutes * 60 + seconds


def enrich_watch_history(df):
    """
    Enrich watch history DataFrame with YouTube API data.

    Adds columns:
        - duration_seconds: Video length in seconds
        - category: YouTube category name
        - is_short: Boolean flag for videos < 60 seconds

    Args:
        df: DataFrame with 'video_id' column

    Returns:
        pd.DataFrame: Enriched DataFrame
    """
    if YOUTUBE_API_KEY is None or YOUTUBE_API_KEY == 'your_actual_api_key_here':
        raise ValueError(
            "YouTube API key not configured. "
            "Please set YOUTUBE_API_KEY in your .env file."
        )

    try:
        youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)
    except Exception as e:
        raise ValueError(f"Failed to initialize YouTube API client: {e}")

    # Get unique video IDs
    video_ids = df['video_id'].unique().tolist()

    # Batch fetch video details (50 videos per request)
    batch_size = 50
    video_details = {}

    for i in range(0, len(video_ids), batch_size):
        batch_ids = video_ids[i:i + batch_size]

        try:
            request = youtube.videos().list(
                part='contentDetails,snippet',
                id=','.join(batch_ids)
            )
            response = request.execute()

            for item in response.get('items', []):
                video_id = item['id']
                duration_str = item['contentDetails']['duration']
                category_id = int(item['snippet'].get('categoryId', 0))

                video_details[video_id] = {
                    'duration_seconds': parse_duration(duration_str),
                    'category_id': category_id,
                    'category': YOUTUBE_CATEGORY_MAPPING.get(category_id, 'Unknown')
                }

        except HttpError as e:
            raise ValueError(f"YouTube API error: {e}")
        except Exception as e:
            raise ValueError(f"Error fetching video details: {e}")

    # Merge video details back to DataFrame
    df['duration_seconds'] = df['video_id'].map(
        lambda vid: video_details.get(vid, {}).get('duration_seconds', 0)
    )
    df['category'] = df['video_id'].map(
        lambda vid: video_details.get(vid, {}).get('category', 'Unknown')
    )
    df['is_short'] = df['duration_seconds'] < SHORT_FORM_DURATION_SECONDS

    return df
