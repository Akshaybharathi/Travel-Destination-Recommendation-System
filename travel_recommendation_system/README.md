# 🌍 Travel Recommendation System

A comprehensive travel recommendation system that suggests destinations based on life situations, moods, budget, season, and climate preferences.

## Features

### 🎯 Smart Recommendations Based On:
- **Life Situations**: Heartbreak, Newlywed, College Students, Family, Solo, Friends
- **Moods**: Happy, Peaceful, Adventurous, Romantic, Healing, Party
- **Budget Ranges**: ₹8K to ₹5L+ with detailed breakdowns
- **Seasons**: Best time to visit each destination
- **Climate**: Sunny, Mild, Breezy, Snowy, Tropical
- **Location**: India, International, or Both

### 💰 Budget Breakdown
- Travel costs
- Accommodation
- Food expenses
- Activity costs

### 🏖️ Destinations Included

#### India:
- Goa (Beach paradise)
- Rishikesh (Spiritual healing)
- Kerala Backwaters (Romantic houseboats)
- Manali (Mountain adventure)
- Udaipur (Royal romance)
- Kasol (Budget backpacking)

#### International:
- Thailand (Tropical adventure)
- Switzerland (Alpine romance)
- Bali (Spiritual healing)
- Japan (Cultural peace)

## Installation & Setup

1. **Clone/Download the project**
```bash
cd travel_recommendation_system
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Open your browser**
```
http://localhost:5000
```

## How to Use

1. **Select your life situation** (heartbreak, newlywed, etc.)
2. **Choose your current mood** (happy, peaceful, etc.)
3. **Set your budget range**
4. **Pick preferred season and climate**
5. **Choose location preference** (India/International/Both)
6. **Click "Get Recommendations"**

The system will show you the best matching destinations with:
- Match score
- Budget breakdown
- Best season to visit
- Climate information
- Recommended activities
- Detailed descriptions

## Project Structure
```
travel_recommendation_system/
├── app.py                 # Main Flask application
├── data/
│   └── destinations.py    # Destination database & logic
├── templates/
│   └── index.html        # Web interface
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   └── js/
│       └── script.js     # Frontend logic
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Customization

### Adding New Destinations
Edit `data/destinations.py` and add new destinations to the `destinations_data` dictionary with:
- Name, life situations, moods
- Budget ranges and breakdowns
- Best seasons and climate
- Activities and description

### Modifying UI
- Edit `templates/index.html` for structure
- Edit `static/css/style.css` for styling
- Edit `static/js/script.js` for functionality

## Example Scenarios

**Heartbreak Recovery**: Recommends Rishikesh, Goa, Bali for healing
**Honeymoon**: Suggests Kerala, Udaipur, Switzerland for romance
**College Trip**: Shows Kasol, Thailand, Goa for budget adventures
**Family Vacation**: Recommends Kerala, Udaipur with family-friendly activities

## Technologies Used
- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Data**: Python dictionaries (easily expandable to database)
- **Styling**: CSS Grid, Flexbox, Gradients