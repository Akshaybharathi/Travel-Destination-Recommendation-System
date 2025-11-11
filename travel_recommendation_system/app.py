from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
import json
from data.destinations import get_recommendations
# Try MySQL analytics, fallback to SQLite
try:
    from data.db_config import db_config
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.analytics import analytics
        print("Using MySQL for analytics")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"Analytics MySQL failed, using SQLite fallback: {e}")
    from data.analytics_fallback import analytics_fallback as analytics
from data.ml_engine import ml_engine
# Try MySQL visualizations, fallback to SQLite
try:
    from data.db_config import db_config
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.visualizations import visualizations
        print("Using MySQL for visualizations")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"Visualizations MySQL failed, using SQLite fallback: {e}")
    from data.visualizations_fallback import visualizations_fallback as visualizations
# Try MySQL first, fallback to SQLite
try:
    from data.db_config import db_config
    # Test MySQL connection
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.user_auth import user_auth
        print("Using MySQL for user authentication")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"MySQL failed, using SQLite fallback: {e}")
    from data.db_fallback import user_auth_fallback as user_auth
from data.route_planner import route_planner

app = Flask(__name__)
app.secret_key = 'travel_rec_secret_key'

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', user=session['user'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            user = user_auth.login_user(email, password)
            if user:
                session['user'] = user
                return redirect(url_for('index'))
            else:
                flash('Invalid email or password')
        except Exception as e:
            print(f"Login error: {e}")
            flash('Database connection error. Please try again.')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        location = request.form.get('location')
        
        user_id = user_auth.register_user(email, password, name, location)
        if user_id:
            user = {'id': user_id, 'name': name, 'location': location, 'email': email}
            session['user'] = user
            return redirect(url_for('index'))
        else:
            flash('Email already exists')
    
    cities = route_planner.get_all_major_cities()
    return render_template('register.html', cities=cities)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/recommend', methods=['POST'])
def recommend():
    # Get form data
    life_situation = request.form.get('life_situation')
    mood = request.form.get('mood')
    budget_range = request.form.get('budget_range')
    season = request.form.get('season')
    climate = request.form.get('climate')
    location_type = request.form.get('location_type')
    
    # Get recommendations
    recommendations = get_recommendations(
        life_situation, mood, budget_range, season, climate, location_type
    )
    
    # Log search for analytics
    search_data = {
        'life_situation': life_situation,
        'mood': mood,
        'budget_range': budget_range,
        'season': season,
        'climate': climate,
        'location_type': location_type
    }
    search_id = analytics.log_search(search_data, len(recommendations))
    
    # Save to user history if logged in
    if 'user' in session:
        user_auth.save_search_history(session['user']['id'], search_data)
    
    # Log interactions for each recommendation
    for rec in recommendations:
        analytics.log_interaction(search_id, rec['destination']['name'], rec['match_score'])
    
    # Add ML-based similar destinations and route information
    enhanced_recommendations = []
    user_location = session.get('user', {}).get('location', 'Chennai')
    
    for rec in recommendations:
        enhanced_rec = rec.copy()
        similar_destinations = ml_engine.get_similar_destinations(
            rec['destination']['name'], 
            3, 
            location_type, 
            budget_range
        )
        enhanced_rec['similar_destinations'] = similar_destinations
        
        # Add route information for all Indian destinations
        dest_name = rec['destination']['name']
        if location_type in ['india', 'both']:
            route_info = route_planner.get_routes(dest_name, user_location)
            enhanced_rec['route_info'] = route_info
        
        enhanced_recommendations.append(enhanced_rec)
    
    # Store in session and redirect
    session['recommendations'] = enhanced_recommendations
    session['form_data'] = search_data
    session['search_id'] = search_id
    
    return redirect(url_for('recommendations'))

@app.route('/recommendations')
def recommendations():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    recommendations = session.get('recommendations', [])
    form_data = session.get('form_data', {})
    return render_template('recommendations.html', recommendations=recommendations, form_data=form_data, user=session['user'])

@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user']['id']
    favorites = user_auth.get_favorites(user_id)
    search_history = user_auth.get_search_history(user_id, 10)
    
    return render_template('profile.html', user=session['user'], favorites=favorites, search_history=search_history)

@app.route('/add_favorite', methods=['POST'])
def add_favorite():
    if 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    
    data = request.get_json()
    user_id = session['user']['id']
    destination = data.get('destination')
    
    user_auth.add_favorite(user_id, destination)
    return jsonify({'status': 'success'})

@app.route('/analytics')
def analytics_dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    # Generate charts
    mood_chart = visualizations.create_mood_trends_chart()
    budget_chart = visualizations.create_budget_distribution_chart()
    seasonal_chart = visualizations.create_seasonal_trends_chart()
    popular_chart = visualizations.create_popular_destinations_chart()
    heatmap_chart = visualizations.create_heatmap_correlation()
    
    # Get summary statistics
    popular_destinations = analytics.get_popular_destinations(5)
    mood_trends = analytics.get_mood_trends()
    
    return render_template('analytics.html', 
                         mood_chart=mood_chart,
                         budget_chart=budget_chart,
                         seasonal_chart=seasonal_chart,
                         popular_chart=popular_chart,
                         heatmap_chart=heatmap_chart,
                         popular_destinations=popular_destinations.to_dict('records') if not popular_destinations.empty else [],
                         mood_trends=mood_trends.to_dict('records') if not mood_trends.empty else [],
                         user=session['user'])

@app.route('/api/rate_destination', methods=['POST'])
def rate_destination():
    data = request.get_json()
    search_id = session.get('search_id')
    if search_id:
        try:
            # Try MySQL first
            from data.db_config import db_config
            conn = db_config.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute('''
                    UPDATE user_interactions 
                    SET rated = %s, clicked = 1
                    WHERE search_id = %s AND destination_name = %s
                ''', (data['rating'], search_id, data['destination']))
                conn.commit()
                cursor.close()
                conn.close()
            else:
                raise Exception("MySQL connection failed")
        except Exception as e:
            # Fallback to SQLite
            import sqlite3
            conn = sqlite3.connect('data/analytics_fallback.db')
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE user_interactions 
                SET rated = ?, clicked = 1
                WHERE search_id = ? AND destination_name = ?
            ''', (data['rating'], search_id, data['destination']))
            conn.commit()
            conn.close()
    
    return jsonify({'status': 'success'})

@app.route('/api/click_destination', methods=['POST'])
def click_destination():
    data = request.get_json()
    search_id = session.get('search_id')
    if search_id:
        try:
            # Try MySQL first
            from data.db_config import db_config
            conn = db_config.get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute('''
                    UPDATE user_interactions 
                    SET clicked = 1
                    WHERE search_id = %s AND destination_name = %s
                ''', (search_id, data['destination']))
                conn.commit()
                cursor.close()
                conn.close()
            else:
                raise Exception("MySQL connection failed")
        except Exception as e:
            # Fallback to SQLite
            import sqlite3
            conn = sqlite3.connect('data/analytics_fallback.db')
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE user_interactions 
                SET clicked = 1
                WHERE search_id = ? AND destination_name = ?
            ''', (search_id, data['destination']))
            conn.commit()
            conn.close()
    
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)