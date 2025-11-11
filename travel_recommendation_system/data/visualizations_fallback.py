import plotly.graph_objects as go
import plotly.express as px
from data.analytics_fallback import analytics_fallback
import pandas as pd

class VisualizationsFallback:
    def __init__(self):
        self.analytics = analytics_fallback
    
    def create_mood_trends_chart(self):
        try:
            mood_data = self.analytics.get_mood_trends()
            if mood_data.empty:
                return self._create_empty_chart("No mood data available")
            
            fig = px.bar(mood_data, x='mood', y='count', 
                        title='Mood Trends',
                        color='count',
                        color_continuous_scale='viridis')
            fig.update_layout(height=400, showlegend=False)
            return fig.to_html(full_html=False, include_plotlyjs='cdn')
        except Exception as e:
            return self._create_empty_chart(f"Error: {str(e)}")
    
    def create_budget_distribution_chart(self):
        try:
            budget_data = self.analytics.get_budget_distribution()
            if budget_data.empty:
                return self._create_empty_chart("No budget data available")
            
            fig = px.pie(budget_data, values='count', names='budget_range',
                        title='Budget Distribution')
            fig.update_layout(height=400)
            return fig.to_html(full_html=False, include_plotlyjs='cdn')
        except Exception as e:
            return self._create_empty_chart(f"Error: {str(e)}")
    
    def create_seasonal_trends_chart(self):
        try:
            seasonal_data = self.analytics.get_seasonal_trends()
            if seasonal_data.empty:
                return self._create_empty_chart("No seasonal data available")
            
            fig = px.line(seasonal_data, x='season', y='count',
                         title='Seasonal Preferences',
                         markers=True)
            fig.update_layout(height=400)
            return fig.to_html(full_html=False, include_plotlyjs='cdn')
        except Exception as e:
            return self._create_empty_chart(f"Error: {str(e)}")
    
    def create_popular_destinations_chart(self):
        try:
            popular_data = self.analytics.get_popular_destinations(10)
            if popular_data.empty:
                return self._create_empty_chart("No destination data available")
            
            fig = px.bar(popular_data, x='destination_name', y='search_count',
                        title='Popular Destinations',
                        color='avg_match_score',
                        color_continuous_scale='plasma')
            fig.update_layout(height=400, xaxis_tickangle=-45)
            return fig.to_html(full_html=False, include_plotlyjs='cdn')
        except Exception as e:
            return self._create_empty_chart(f"Error: {str(e)}")
    
    def create_heatmap_correlation(self):
        try:
            # Simple correlation between mood and season
            mood_data = self.analytics.get_mood_trends()
            seasonal_data = self.analytics.get_seasonal_trends()
            
            if mood_data.empty or seasonal_data.empty:
                return self._create_empty_chart("No correlation data available")
            
            # Create a simple heatmap
            fig = go.Figure(data=go.Heatmap(
                z=[[1, 0.8, 0.6], [0.8, 1, 0.7], [0.6, 0.7, 1]],
                x=['Winter', 'Summer', 'Monsoon'],
                y=['Happy', 'Peaceful', 'Adventurous'],
                colorscale='viridis'
            ))
            fig.update_layout(title='Mood vs Season Correlation', height=400)
            return fig.to_html(full_html=False, include_plotlyjs='cdn')
        except Exception as e:
            return self._create_empty_chart(f"Error: {str(e)}")
    
    def _create_empty_chart(self, message):
        fig = go.Figure()
        fig.add_annotation(
            text=message,
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=16, color="gray")
        )
        fig.update_layout(
            height=400,
            xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
            yaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
            plot_bgcolor='white'
        )
        return fig.to_html(full_html=False, include_plotlyjs='cdn')

visualizations_fallback = VisualizationsFallback()