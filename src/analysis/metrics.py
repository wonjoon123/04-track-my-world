"""
Calculate attention and concentration metrics.
"""
import pandas as pd
from config.settings import (
    SESSION_TIMEOUT_MINUTES,
    MAX_LAST_VIDEO_MINUTES,
    PRODUCTIVE_CATEGORIES,
    ENTERTAINMENT_CATEGORIES
)


def estimate_watch_time(df):
    """
    Estimate actual watch time for each video.

    Logic:
    - Calculate time until next video
    - Cap at video duration (handles multiple tabs, background play)
    - If gap > 15 minutes, treat as session end
    - For last video, use min(duration, 15 minutes)

    Args:
        df: DataFrame with timestamp and duration_seconds columns

    Returns:
        pd.Series: Estimated watch time in seconds for each video
    """
    watch_times = []
    session_timeout_seconds = SESSION_TIMEOUT_MINUTES * 60
    max_last_video_seconds = MAX_LAST_VIDEO_MINUTES * 60

    for i, row in df.iterrows():
        video_duration = row['duration_seconds']

        # Last video in dataset
        if i == len(df) - 1:
            estimated_time = min(video_duration, max_last_video_seconds)
            watch_times.append(estimated_time)
            continue

        # Calculate time to next video
        next_timestamp = df.iloc[i + 1]['timestamp']
        time_to_next = (next_timestamp - row['timestamp']).total_seconds()

        # Session gap detected
        if time_to_next > session_timeout_seconds:
            estimated_time = min(video_duration, session_timeout_seconds)
        else:
            # Normal case: cap at video duration
            estimated_time = min(time_to_next, video_duration)

        watch_times.append(estimated_time)

    return pd.Series(watch_times, index=df.index)


def calculate_all_metrics(df):
    """
    Calculate all attention metrics, separated by shorts and long-form videos.

    Args:
        df: DataFrame with enriched watch history

    Returns:
        dict: Dictionary of calculated metrics and insights
    """
    # Estimate watch time
    df['estimated_watch_time'] = estimate_watch_time(df)

    # Calculate retention rate
    df['retention_rate'] = df.apply(
        lambda row: row['estimated_watch_time'] / row['duration_seconds']
        if row['duration_seconds'] > 0 else 0,
        axis=1
    )

    # Classify content type
    df['content_type'] = df['category'].apply(
        lambda cat: 'Productive' if cat in PRODUCTIVE_CATEGORIES
        else 'Entertainment' if cat in ENTERTAINMENT_CATEGORIES
        else 'Other'
    )

    # Split into shorts and long-form
    df_shorts = df[df['is_short'] == True]
    df_long = df[df['is_short'] == False]

    # Calculate metrics for shorts
    shorts_metrics = _calculate_metrics_for_subset(df_shorts, "Shorts")

    # Calculate metrics for long-form
    long_metrics = _calculate_metrics_for_subset(df_long, "Long-form")

    # Overall metrics
    total_videos = len(df)
    total_watch_time_seconds = df['estimated_watch_time'].sum()
    total_watch_time_hours = total_watch_time_seconds / 3600

    productive_time = df[df['content_type'] == 'Productive']['estimated_watch_time'].sum()
    entertainment_time = df[df['content_type'] == 'Entertainment']['estimated_watch_time'].sum()
    productive_hours = productive_time / 3600
    entertainment_hours = entertainment_time / 3600

    # Dopamine index
    shorts_percentage = len(df_shorts) / total_videos if total_videos > 0 else 0
    time_span_hours = (df['timestamp'].max() - df['timestamp'].min()).total_seconds() / 3600
    videos_per_hour = total_videos / time_span_hours if time_span_hours > 0 else 0
    switching_rate = min(videos_per_hour / 20, 1)
    dopamine_index = (shorts_percentage * 0.6 + switching_rate * 0.4) * 100

    # Concentration score
    concentration_score = (productive_time / total_watch_time_seconds * 100
                          if total_watch_time_seconds > 0 else 0)

    # Generate insights
    insights = []

    # Shorts vs long-form insight
    if shorts_percentage > 0.7:
        insights.append(f"{shorts_percentage*100:.0f}% shorts - you prefer quick content!")
    elif shorts_percentage < 0.3:
        insights.append(f"{shorts_percentage*100:.0f}% shorts - you prefer longer content!")
    else:
        insights.append(f"Balanced mix: {shorts_percentage*100:.0f}% shorts, {(1-shorts_percentage)*100:.0f}% long-form")

    # Retention comparison
    if shorts_metrics['mean_retention'] > 0 and long_metrics['mean_retention'] > 0:
        if long_metrics['mean_retention'] < 0.3:
            insights.append(f"Long videos: {long_metrics['mean_retention']*100:.0f}% retention - try watching fewer, more relevant videos")
        elif long_metrics['mean_retention'] > 0.6:
            insights.append(f"Long videos: {long_metrics['mean_retention']*100:.0f}% retention - great focus on longer content!")

    # Concentration insight
    if concentration_score >= 60:
        insights.append(f"{concentration_score:.0f}% productive content - you're on track!")
    elif concentration_score >= 40:
        insights.append(f"{concentration_score:.0f}% productive content - good balance.")
    else:
        insights.append(f"Only {concentration_score:.0f}% productive content - try increasing educational videos.")

    # Dopamine index insight
    if dopamine_index < 40:
        insights.append(f"Dopamine index: {dopamine_index:.0f} (healthy) - you maintain good attention control.")
    elif dopamine_index < 60:
        insights.append(f"Dopamine index: {dopamine_index:.0f} (moderate) - watch for overstimulation.")
    else:
        insights.append(f"Dopamine index: {dopamine_index:.0f} (high) - reduce rapid video switching.")

    return {
        'total_videos': total_videos,
        'total_watch_time_hours': total_watch_time_hours,
        'dopamine_index': dopamine_index,
        'concentration_score': concentration_score,
        'productive_hours': productive_hours,
        'entertainment_hours': entertainment_hours,
        'insights': insights,
        'shorts_metrics': shorts_metrics,
        'long_metrics': long_metrics,
        'df_enriched': df
    }


def _calculate_metrics_for_subset(df_subset, label):
    """
    Calculate metrics for a subset of videos (shorts or long-form).

    Args:
        df_subset: DataFrame subset (shorts or long-form)
        label: Label for this subset (e.g., "Shorts" or "Long-form")

    Returns:
        dict: Metrics for this subset
    """
    if len(df_subset) == 0:
        return {
            'label': label,
            'count': 0,
            'watch_time_hours': 0,
            'mean_retention': 0,
            'fully_watched_count': 0,
            'fully_watched_percentage': 0
        }

    count = len(df_subset)
    watch_time_seconds = df_subset['estimated_watch_time'].sum()
    watch_time_hours = watch_time_seconds / 3600
    mean_retention = df_subset['retention_rate'].mean()
    fully_watched_count = (df_subset['retention_rate'] >= 0.8).sum()
    fully_watched_percentage = (fully_watched_count / count * 100) if count > 0 else 0

    return {
        'label': label,
        'count': int(count),
        'watch_time_hours': watch_time_hours,
        'mean_retention': mean_retention,
        'fully_watched_count': int(fully_watched_count),
        'fully_watched_percentage': fully_watched_percentage
    }
