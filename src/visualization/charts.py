"""
Generate Plotly visualizations for watch history analysis.
"""
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


def create_daily_trend_chart(df):
    """
    Create daily watch time trend chart with productive vs entertainment split.

    Args:
        df: DataFrame with timestamp, estimated_watch_time, content_type columns

    Returns:
        plotly.graph_objects.Figure
    """
    # Group by date and content type
    df['date'] = df['timestamp'].dt.date

    daily_data = df.groupby(['date', 'content_type'])['estimated_watch_time'].sum().reset_index()
    daily_data['hours'] = daily_data['estimated_watch_time'] / 3600

    # Pivot to get separate columns for each content type
    pivot_data = daily_data.pivot(index='date', columns='content_type', values='hours').fillna(0)

    # Create figure
    fig = go.Figure()

    # Add traces for each content type
    if 'Productive' in pivot_data.columns:
        fig.add_trace(go.Scatter(
            x=pivot_data.index,
            y=pivot_data['Productive'],
            mode='lines+markers',
            name='Productive',
            line=dict(color='#2E86AB', width=3),
            marker=dict(size=6)
        ))

    if 'Entertainment' in pivot_data.columns:
        fig.add_trace(go.Scatter(
            x=pivot_data.index,
            y=pivot_data['Entertainment'],
            mode='lines+markers',
            name='Entertainment',
            line=dict(color='#F24236', width=3),
            marker=dict(size=6)
        ))

    if 'Other' in pivot_data.columns:
        fig.add_trace(go.Scatter(
            x=pivot_data.index,
            y=pivot_data['Other'],
            mode='lines+markers',
            name='Other',
            line=dict(color='#A6A6A6', width=2, dash='dot'),
            marker=dict(size=4)
        ))

    # Update layout
    fig.update_layout(
        title='Daily Watch Time Trend',
        xaxis_title='Date',
        yaxis_title='Hours Watched',
        hovermode='x unified',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    return fig


def create_category_pie_chart(df):
    """
    Create pie chart showing time distribution across categories.

    Args:
        df: DataFrame with category and estimated_watch_time columns

    Returns:
        plotly.graph_objects.Figure
    """
    # Group by category
    category_time = df.groupby('category')['estimated_watch_time'].sum().reset_index()
    category_time['hours'] = category_time['estimated_watch_time'] / 3600
    category_time = category_time.sort_values('hours', ascending=False)

    # Define color scheme
    from config.settings import PRODUCTIVE_CATEGORIES, ENTERTAINMENT_CATEGORIES

    colors = []
    for cat in category_time['category']:
        if cat in PRODUCTIVE_CATEGORIES:
            colors.append('#2E86AB')  # Blue for productive
        elif cat in ENTERTAINMENT_CATEGORIES:
            colors.append('#F24236')  # Red for entertainment
        else:
            colors.append('#A6A6A6')  # Gray for other

    # Create pie chart
    fig = go.Figure(data=[go.Pie(
        labels=category_time['category'],
        values=category_time['hours'],
        marker=dict(colors=colors),
        hovertemplate='<b>%{label}</b><br>%{value:.1f} hours<br>%{percent}<extra></extra>'
    )])

    fig.update_layout(
        title='Time Distribution by Category',
        template='plotly_white',
        height=400
    )

    return fig


def create_retention_histogram(df):
    """
    Create histogram showing distribution of retention rates for shorts vs long-form.

    Args:
        df: DataFrame with retention_rate and is_short columns

    Returns:
        plotly.graph_objects.Figure
    """
    # Split data
    df_shorts = df[df['is_short'] == True]
    df_long = df[df['is_short'] == False]

    fig = go.Figure()

    # Add shorts histogram (red)
    if len(df_shorts) > 0:
        fig.add_trace(go.Histogram(
            x=df_shorts['retention_rate'] * 100,
            nbinsx=20,
            name='Shorts (<60s)',
            marker=dict(
                color='#F24236',
                opacity=0.7,
                line=dict(color='white', width=1)
            ),
            hovertemplate='Shorts<br>Retention: %{x:.0f}%<br>Count: %{y}<extra></extra>'
        ))

    # Add long-form histogram (green)
    if len(df_long) > 0:
        fig.add_trace(go.Histogram(
            x=df_long['retention_rate'] * 100,
            nbinsx=20,
            name='Long-form (≥60s)',
            marker=dict(
                color='#2EAB6B',
                opacity=0.7,
                line=dict(color='white', width=1)
            ),
            hovertemplate='Long-form<br>Retention: %{x:.0f}%<br>Count: %{y}<extra></extra>'
        ))

    # Add vertical line at 80% (fully watched threshold)
    fig.add_vline(
        x=80,
        line_dash="dash",
        line_color="gray",
        annotation_text="Fully Watched (80%)",
        annotation_position="top right"
    )

    fig.update_layout(
        title='Video Retention Rate Distribution',
        xaxis_title='Retention Rate (%)',
        yaxis_title='Number of Videos',
        template='plotly_white',
        barmode='overlay',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    return fig
