import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler

# Enhanced destination database
destinations_data = {
    'Bali': {
        'country': 'Indonesia',
        'type': 'Beach',
        'avg_cost': 800,
        'best_season': 'Summer',
        'rating': 4.7,
        'activities': ['Beach', 'Adventure', 'Relaxation'],
        'description': 'Island with coral reefs and surfing.',
        'budget_category': 'Medium',
        'weather': 'Tropical',
        'climate_score': {'sunny': 0.9, 'tropical': 1.0, 'mild': 0.3, 'breezy': 0.7, 'snowy': 0.0}
    },
    'Paris': {
        'country': 'France',
        'type': 'Cultural',
        'avg_cost': 1000,
        'best_season': 'Spring',
        'rating': 4.8,
        'activities': ['Culture', 'Romance', 'Shopping'],
        'description': 'City of lights with art and fashion.',
        'budget_category': 'High',
        'weather': 'Mild',
        'climate_score': {'sunny': 0.6, 'tropical': 0.0, 'mild': 1.0, 'breezy': 0.8, 'snowy': 0.2}
    },
    'Tokyo': {
        'country': 'Japan',
        'type': 'Cultural',
        'avg_cost': 950,
        'best_season': 'Autumn',
        'rating': 4.6,
        'activities': ['Culture', 'Shopping', 'Technology'],
        'description': 'Mix of tradition and innovation.',
        'budget_category': 'High',
        'weather': 'Mild',
        'climate_score': {'sunny': 0.7, 'tropical': 0.0, 'mild': 1.0, 'breezy': 0.6, 'snowy': 0.3}
    },
    'Goa': {
        'country': 'India',
        'type': 'Beach',
        'avg_cost': 400,
        'best_season': 'Winter',
        'rating': 4.5,
        'activities': ['Beach', 'Party', 'Relaxation'],
        'description': 'Indian beach paradise with nightlife.',
        'budget_category': 'Low',
        'weather': 'Tropical',
        'climate_score': {'sunny': 1.0, 'tropical': 0.9, 'mild': 0.4, 'breezy': 0.8, 'snowy': 0.0}
    },
    'Manali': {
        'country': 'India',
        'type': 'Mountain',
        'avg_cost': 300,
        'best_season': 'Winter',
        'rating': 4.4,
        'activities': ['Adventure', 'Snow', 'Nature'],
        'description': 'Himalayan destination for snow lovers.',
        'budget_category': 'Low',
        'weather': 'Snowy',
        'climate_score': {'sunny': 0.3, 'tropical': 0.0, 'mild': 0.6, 'breezy': 0.9, 'snowy': 1.0}
    },
    'Rishikesh': {
        'country': 'India',
        'type': 'Adventure',
        'avg_cost': 250,
        'best_season': 'Spring',
        'rating': 4.3,
        'activities': ['Adventure', 'Spiritual', 'Nature'],
        'description': 'Yoga capital with river rafting.',
        'budget_category': 'Low',
        'weather': 'Mild',
        'climate_score': {'sunny': 0.8, 'tropical': 0.2, 'mild': 1.0, 'breezy': 0.7, 'snowy': 0.0}
    },
    'Kerala': {
        'country': 'India',
        'type': 'Nature',
        'avg_cost': 500,
        'best_season': 'Winter',
        'rating': 4.6,
        'activities': ['Nature', 'Relaxation', 'Culture'],
        'description': 'Gods own country with backwaters.',
        'budget_category': 'Medium',
        'weather': 'Tropical',
        'climate_score': {'sunny': 0.7, 'tropical': 1.0, 'mild': 0.5, 'breezy': 0.6, 'snowy': 0.0}
    },
    'Switzerland': {
        'country': 'Switzerland',
        'type': 'Mountain',
        'avg_cost': 1500,
        'best_season': 'Winter',
        'rating': 4.9,
        'activities': ['Adventure', 'Snow', 'Romance'],
        'description': 'Alpine paradise with pristine mountains.',
        'budget_category': 'High',
        'weather': 'Snowy',
        'climate_score': {'sunny': 0.4, 'tropical': 0.0, 'mild': 0.3, 'breezy': 0.8, 'snowy': 1.0}
    },
    'Thailand': {
        'country': 'Thailand',
        'type': 'Beach',
        'avg_cost': 600,
        'best_season': 'Winter',
        'rating': 4.5,
        'activities': ['Beach', 'Adventure', 'Culture'],
        'description': 'Tropical beaches with rich culture.',
        'budget_category': 'Medium',
        'weather': 'Tropical',
        'climate_score': {'sunny': 0.9, 'tropical': 1.0, 'mild': 0.2, 'breezy': 0.7, 'snowy': 0.0}
    },
    'Udaipur': {
        'country': 'India',
        'type': 'Cultural',
        'avg_cost': 450,
        'best_season': 'Winter',
        'rating': 4.7,
        'activities': ['Culture', 'Romance', 'History'],
        'description': 'City of lakes with royal palaces.',
        'budget_category': 'Medium',
        'weather': 'Mild',
        'climate_score': {'sunny': 0.8, 'tropical': 0.1, 'mild': 1.0, 'breezy': 0.5, 'snowy': 0.0}
    }
}

class TravelRecommendationSystem:
    def __init__(self):
        self.df = pd.DataFrame.from_dict(destinations_data, orient='index')
        self.df.reset_index(inplace=True)
        self.df.rename(columns={'index': 'destination'}, inplace=True)
        self.scaler = StandardScaler()
        self._prepare_features()
    
    def _prepare_features(self):
        # Create feature vectors for content-based filtering
        self.df['activities_str'] = self.df['activities'].apply(lambda x: ' '.join(x))
        self.df['features'] = (self.df['type'] + ' ' + 
                              self.df['budget_category'] + ' ' + 
                              self.df['weather'] + ' ' + 
                              self.df['best_season'] + ' ' + 
                              self.df['activities_str'])
        
        # TF-IDF vectorization
        self.tfidf = TfidfVectorizer(stop_words='english')
        self.feature_matrix = self.tfidf.fit_transform(self.df['features'])
        
        # Numerical features for hybrid approach
        numerical_features = ['avg_cost', 'rating']
        self.numerical_matrix = self.scaler.fit_transform(self.df[numerical_features])
    
    def get_content_based_recommendations(self, user_preferences, top_n=5):
        # Create user preference vector
        user_query = f"{user_preferences.get('type', '')} {user_preferences.get('budget', '')} {user_preferences.get('weather', '')} {user_preferences.get('season', '')}"
        user_vector = self.tfidf.transform([user_query])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(user_vector, self.feature_matrix).flatten()
        
        # Apply additional filters
        filtered_indices = self._apply_filters(user_preferences)
        
        # Get top recommendations
        recommendations = []
        for idx in filtered_indices:
            if similarities[idx] > 0:
                dest_data = self.df.iloc[idx].to_dict()
                dest_data['similarity_score'] = similarities[idx]
                dest_data['match_percentage'] = min(100, int(similarities[idx] * 100 * 2))
                recommendations.append(dest_data)
        
        # Sort by similarity and return top N
        recommendations.sort(key=lambda x: x['similarity_score'], reverse=True)
        return recommendations[:top_n]
    
    def _apply_filters(self, preferences):
        indices = list(range(len(self.df)))
        
        # Budget filter
        if preferences.get('budget'):
            budget_map = {'low': [0, 500], 'medium': [400, 1000], 'high': [800, 2000]}
            if preferences['budget'] in budget_map:
                min_cost, max_cost = budget_map[preferences['budget']]
                indices = [i for i in indices if min_cost <= self.df.iloc[i]['avg_cost'] <= max_cost]
        
        # Climate filter
        if preferences.get('climate'):
            climate = preferences['climate']
            indices = [i for i in indices if 
                      destinations_data[self.df.iloc[i]['destination']]['climate_score'].get(climate, 0) > 0.5]
        
        return indices
    
    def get_statistics(self):
        stats = {
            'popular_destinations': self.df.nlargest(5, 'rating')[['destination', 'rating']].to_dict('records'),
            'budget_distribution': self.df['budget_category'].value_counts().to_dict(),
            'type_distribution': self.df['type'].value_counts().to_dict(),
            'seasonal_trends': self.df['best_season'].value_counts().to_dict(),
            'avg_cost_by_type': self.df.groupby('type')['avg_cost'].mean().to_dict()
        }
        return stats

# Initialize the recommendation system
recommendation_system = TravelRecommendationSystem()

def get_enhanced_recommendations(preferences):
    return recommendation_system.get_content_based_recommendations(preferences)

def get_travel_statistics():
    return recommendation_system.get_statistics()