import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
import sqlite3
from .destinations import destinations_data

class MLRecommendationEngine:
    def __init__(self):
        self.destinations_df = self._prepare_destinations_data()
        self.similarity_matrix = None
        self.clusters = None
        self._build_similarity_matrix()
        self._cluster_destinations()
    
    def _prepare_destinations_data(self):
        all_destinations = []
        for location_type, destinations in destinations_data.items():
            for dest in destinations:
                dest_data = dest.copy()
                dest_data['location_type'] = location_type
                dest_data['life_situations_str'] = ' '.join(dest['life_situations'])
                dest_data['moods_str'] = ' '.join(dest['moods'])
                dest_data['climate_str'] = ' '.join(dest['climate'])
                dest_data['activities_str'] = ' '.join(dest['activities'])
                all_destinations.append(dest_data)
        
        return pd.DataFrame(all_destinations)
    
    def _build_similarity_matrix(self):
        # Create feature vectors for destinations
        features = []
        for _, dest in self.destinations_df.iterrows():
            feature_text = f"{dest['life_situations_str']} {dest['moods_str']} {dest['climate_str']} {dest['activities_str']}"
            features.append(feature_text)
        
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(features)
        self.similarity_matrix = cosine_similarity(tfidf_matrix)
    
    def _cluster_destinations(self):
        # Cluster destinations based on features
        features = []
        for _, dest in self.destinations_df.iterrows():
            feature_vector = [
                len(dest['life_situations']),
                len(dest['moods']),
                len(dest['climate']),
                len(dest['activities']),
                1 if 'adventure' in dest['moods'] else 0,
                1 if 'peaceful' in dest['moods'] else 0,
                1 if 'romantic' in dest['moods'] else 0
            ]
            features.append(feature_vector)
        
        kmeans = KMeans(n_clusters=5, random_state=42)
        self.clusters = kmeans.fit_predict(features)
        self.destinations_df['cluster'] = self.clusters
    
    def get_similar_destinations(self, destination_name, top_n=5, location_filter=None, budget_filter=None):
        try:
            dest_idx = self.destinations_df[self.destinations_df['name'] == destination_name].index[0]
            similarities = self.similarity_matrix[dest_idx]
            
            similar_destinations = []
            # Sort by similarity but filter results
            similar_indices = similarities.argsort()[::-1]
            
            for idx in similar_indices:
                if idx != dest_idx and len(similar_destinations) < top_n:
                    candidate_dest = self.destinations_df.iloc[idx]
                    
                    # Apply location filter - if searching India only, show only Indian destinations
                    if location_filter == 'india' and candidate_dest['location_type'] != 'india':
                        continue
                    
                    # Apply budget filter - check if any budget range overlaps
                    if budget_filter:
                        candidate_budgets = candidate_dest['budget_ranges']
                        budget_compatible = False
                        
                        # Extract budget numbers for comparison
                        user_budget_max = self._extract_budget_max(budget_filter)
                        
                        for candidate_budget in candidate_budgets:
                            candidate_budget_min = self._extract_budget_min(candidate_budget)
                            if candidate_budget_min <= user_budget_max:
                                budget_compatible = True
                                break
                        
                        if not budget_compatible:
                            continue
                    
                    similar_destinations.append({
                        'name': candidate_dest['name'],
                        'similarity_score': similarities[idx]
                    })
            
            return similar_destinations
        except:
            return []
    
    def _extract_budget_max(self, budget_range):
        """Extract maximum budget from range like '15k-30k'"""
        try:
            if 'k' in budget_range.lower():
                parts = budget_range.lower().replace('k', '').split('-')
                return int(parts[-1]) * 1000
            return 50000  # Default fallback
        except:
            return 50000
    
    def _extract_budget_min(self, budget_range):
        """Extract minimum budget from range like '15k-30k'"""
        try:
            if 'k' in budget_range.lower():
                parts = budget_range.lower().replace('k', '').split('-')
                return int(parts[0]) * 1000
            return 10000  # Default fallback
        except:
            return 10000
    
    def get_cluster_recommendations(self, destination_name, top_n=3):
        try:
            dest_cluster = self.destinations_df[self.destinations_df['name'] == destination_name]['cluster'].iloc[0]
            cluster_destinations = self.destinations_df[self.destinations_df['cluster'] == dest_cluster]
            cluster_destinations = cluster_destinations[cluster_destinations['name'] != destination_name]
            
            return cluster_destinations.head(top_n)['name'].tolist()
        except:
            return []
    
    def predict_user_preferences(self, user_history):
        # Analyze user's past searches to predict preferences
        if not user_history:
            return {}
        
        mood_counts = {}
        budget_counts = {}
        season_counts = {}
        
        for search in user_history:
            mood_counts[search.get('mood', '')] = mood_counts.get(search.get('mood', ''), 0) + 1
            budget_counts[search.get('budget_range', '')] = budget_counts.get(search.get('budget_range', ''), 0) + 1
            season_counts[search.get('season', '')] = season_counts.get(search.get('season', ''), 0) + 1
        
        return {
            'preferred_mood': max(mood_counts, key=mood_counts.get) if mood_counts else None,
            'preferred_budget': max(budget_counts, key=budget_counts.get) if budget_counts else None,
            'preferred_season': max(season_counts, key=season_counts.get) if season_counts else None
        }

ml_engine = MLRecommendationEngine()