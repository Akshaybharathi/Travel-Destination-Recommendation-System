import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from data.enhanced_destinations import recommendation_system
import io
import base64

plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def create_visualizations():
    df = recommendation_system.df
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Travel Destination Analytics Dashboard', fontsize=16, fontweight='bold')
    
    # 1. Top Destinations by Rating
    top_destinations = df.nlargest(8, 'rating')
    axes[0, 0].barh(top_destinations['destination'], top_destinations['rating'], color='skyblue')
    axes[0, 0].set_title('Top Rated Destinations')
    axes[0, 0].set_xlabel('Rating')
    
    # 2. Average Cost by Destination Type
    cost_by_type = df.groupby('type')['avg_cost'].mean()
    axes[0, 1].bar(cost_by_type.index, cost_by_type.values, color='lightcoral')
    axes[0, 1].set_title('Average Cost by Destination Type')
    axes[0, 1].set_ylabel('Average Cost ($)')
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # 3. Seasonal Travel Trends
    seasonal_counts = df['best_season'].value_counts()
    axes[1, 0].pie(seasonal_counts.values, labels=seasonal_counts.index, autopct='%1.1f%%', startangle=90)
    axes[1, 0].set_title('Best Season Distribution')
    
    # 4. Budget Category Distribution
    budget_counts = df['budget_category'].value_counts()
    axes[1, 1].bar(budget_counts.index, budget_counts.values, color='lightgreen')
    axes[1, 1].set_title('Destinations by Budget Category')
    axes[1, 1].set_ylabel('Number of Destinations')
    
    plt.tight_layout()
    
    # Save plot to base64 string
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
    img_buffer.seek(0)
    img_string = base64.b64encode(img_buffer.read()).decode()
    plt.close()
    
    return img_string

def create_recommendation_chart(recommendations):
    if not recommendations:
        return None
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    destinations = [rec['destination'] for rec in recommendations]
    scores = [rec['match_percentage'] for rec in recommendations]
    costs = [rec['avg_cost'] for rec in recommendations]
    
    # Create scatter plot
    scatter = ax.scatter(costs, scores, s=200, alpha=0.7, c=range(len(destinations)), cmap='viridis')
    
    # Add labels
    for i, dest in enumerate(destinations):
        ax.annotate(dest, (costs[i], scores[i]), xytext=(5, 5), textcoords='offset points')
    
    ax.set_xlabel('Average Cost ($)')
    ax.set_ylabel('Match Percentage (%)')
    ax.set_title('Recommended Destinations: Cost vs Match Score')
    ax.grid(True, alpha=0.3)
    
    # Save to base64
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
    img_buffer.seek(0)
    img_string = base64.b64encode(img_buffer.read()).decode()
    plt.close()
    
    return img_string