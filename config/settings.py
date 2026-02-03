"""
Configuration settings for Track My World application.
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# YouTube API Configuration
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')

# YouTube Category ID Mapping (API returns numeric IDs)
YOUTUBE_CATEGORY_MAPPING = {
    1: "Film & Animation",
    2: "Autos & Vehicles",
    10: "Music",
    15: "Pets & Animals",
    17: "Sports",
    19: "Travel & Events",
    20: "Gaming",
    22: "People & Blogs",
    23: "Comedy",
    24: "Entertainment",
    25: "News & Politics",
    26: "Howto & Style",
    27: "Education",
    28: "Science & Technology",
    29: "Nonprofits & Activism"
}

# Category Classifications
PRODUCTIVE_CATEGORIES = [
    "Education",
    "Science & Technology",
    "News & Politics",
    "Howto & Style",
    "Nonprofits & Activism"
]

ENTERTAINMENT_CATEGORIES = [
    "Entertainment",
    "Gaming",
    "Music",
    "Comedy",
    "Sports"
]

# Thresholds
SHORT_FORM_DURATION_SECONDS = 60
SESSION_TIMEOUT_MINUTES = 15
MAX_LAST_VIDEO_MINUTES = 15

# Default date range filter (days)
DEFAULT_DATE_RANGE_DAYS = 30

# File upload limits
MAX_FILE_SIZE_MB = 50
