import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from .analytics import analytics
import io
import base64

class TravelVisualizations:
    def __init__(self):
        self.analytics = analytics
    
    def create_mood_trends_chart(self):
        df = self.analytics.get_mood_trends()
        if df.empty:
            return None
        
        fig = px.pie(df, values='count', names='mood', 
                     title='Popular Moods for Travel',
                     color_discrete_sequence=px.colors.qualitative.Set3)
        return fig.to_html(include_plotlyjs='cdn')
    
    def create_budget_distribution_chart(self):
        df = self.analytics.get_budget_distribution()
        if df.empty:
            return None
        
        fig = px.bar(df, x='budget_range', y='count',
                     title='Budget Range Distribution',
                     color='count',
                     color_continuous_scale='viridis')
        fig.update_layout(xaxis_tickangle=-45)
        return fig.to_html(include_plotlyjs='cdn')
    
    def create_seasonal_trends_chart(self):
        df = self.analytics.get_seasonal_trends()
        if df.empty:
            return None
        
        fig = px.line(df, x='season', y='count',
                      title='Seasonal Travel Preferences',
                      markers=True)
        return fig.to_html(include_plotlyjs='cdn')
    
    def create_popular_destinations_chart(self):
        df = self.analytics.get_popular_destinations()
        if df.empty:
            return None
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=df['destination_name'],
            y=df['search_count'],
            name='Search Count',
            marker_color='lightblue'
        ))
        
        fig.add_trace(go.Scatter(
            x=df['destination_name'],
            y=df['avg_match_score'],
            mode='lines+markers',
            name='Avg Match Score',
            yaxis='y2',
            marker_color='red'
        ))
        
        fig.update_layout(
            title='Popular Destinations vs Match Scores',
            xaxis_title='Destinations',
            yaxis_title='Search Count',
            yaxis2=dict(title='Average Match Score', overlaying='y', side='right'),
            xaxis_tickangle=-45
        )
        
        return fig.to_html(include_plotlyjs='cdn')
    
    def create_heatmap_correlation(self):
        # Create correlation heatmap for mood vs season preferences
        try:
            import sqlite3
            conn = sqlite3.connect(self.analytics.db_path)
            df = pd.read_sql_query('''
                SELECT mood, season, COUNT(*) as count
                FROM user_searches
                GROUP BY mood, season
            ''', conn)
            conn.close()
            
            if df.empty:
                return None
            
            pivot_df = df.pivot(index='mood', columns='season', values='count').fillna(0)
            
            fig = px.imshow(pivot_df, 
                           title='Mood vs Season Correlation Heatmap',
                           color_continuous_scale='viridis')
            return fig.to_html(include_plotlyjs='cdn')
        except:
            return None
    
    def generate_matplotlib_chart(self, chart_type='mood_trends'):
        plt.style.use('seaborn-v0_8')
        fig, ax = plt.subplots(figsize=(10, 6))
        
        if chart_type == 'mood_trends':
            df = self.analytics.get_mood_trends()
            if not df.empty:
                ax.pie(df['count'], labels=df['mood'], autopct='%1.1f%%')
                ax.set_title('Travel Mood Distribution')
        
        elif chart_type == 'budget_distribution':
            df = self.analytics.get_budget_distribution()
            if not df.empty:
                sns.barplot(data=df, x='budget_range', y='count', ax=ax)
                ax.set_title('Budget Range Preferences')
                ax.tick_params(axis='x', rotation=45)
        
        # Convert to base64 for embedding in HTML
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        
        return f"data:image/png;base64,{img_base64}"

visualizations = TravelVisualizations()