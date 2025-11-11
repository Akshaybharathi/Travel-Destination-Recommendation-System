destinations_data = {
    "india": [
        # Tamil Nadu
        {
            "name": "Ooty (Tamil Nadu)",
            "life_situations": ["newlywed", "family", "romantic"],
            "moods": ["romantic", "peaceful", "happy"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["april-june", "september-november"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹4K", "stay": "₹10K", "food": "₹6K", "activities": "₹10K"},
                "30k-50k": {"travel": "₹6K", "stay": "₹18K", "food": "₹12K", "activities": "₹14K"}
            },
            "activities": ["Toy train ride", "Tea gardens", "Lake boating", "Rose garden"],
            "description": "Queen of Hill Stations with romantic charm"
        },
        {
            "name": "Kodaikanal (Tamil Nadu)",
            "life_situations": ["heartbreak", "college_students", "friends"],
            "moods": ["peaceful", "healing", "adventurous"],
            "budget_ranges": ["12k-25k", "25k-40k"],
            "best_seasons": ["april-june", "september-october"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹3K", "stay": "₹8K", "food": "₹5K", "activities": "₹9K"},
                "25k-40k": {"travel": "₹5K", "stay": "₹15K", "food": "₹8K", "activities": "₹12K"}
            },
            "activities": ["Star gazing", "Trekking", "Cycling", "Photography"],
            "description": "Princess of Hill Stations for peaceful retreat"
        },
        {
            "name": "Rameswaram (Tamil Nadu)",
            "life_situations": ["spiritual", "family", "solo"],
            "moods": ["peaceful", "healing", "spiritual"],
            "budget_ranges": ["10k-20k", "20k-35k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "breezy"],
            "budget_breakdown": {
                "10k-20k": {"travel": "₹4K", "stay": "₹6K", "food": "₹4K", "activities": "₹6K"},
                "20k-35k": {"travel": "₹6K", "stay": "₹12K", "food": "₹8K", "activities": "₹9K"}
            },
            "activities": ["Temple visits", "Beach walks", "Pilgrimage", "Coral bridge"],
            "description": "Sacred island with spiritual significance"
        },
        {
            "name": "Goa",
            "life_situations": ["heartbreak", "college_students", "friends"],
            "moods": ["happy", "party", "relaxed"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "breezy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹5K", "stay": "₹8K", "food": "₹6K", "activities": "₹6K"},
                "30k-50k": {"travel": "₹8K", "stay": "₹15K", "food": "₹12K", "activities": "₹15K"}
            },
            "activities": ["Beach walks", "Water sports", "Nightlife", "Sunset viewing"],
            "description": "Perfect for healing and fun with beautiful beaches"
        },
        {
            "name": "Rishikesh (Uttarakhand)",
            "life_situations": ["heartbreak", "solo", "spiritual"],
            "moods": ["peaceful", "healing", "adventurous", "depression"],
            "budget_ranges": ["10k-25k", "25k-40k"],
            "best_seasons": ["september-april"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "10k-25k": {"travel": "₹3K", "stay": "₹6K", "food": "₹4K", "activities": "₹7K"},
                "25k-40k": {"travel": "₹5K", "stay": "₹12K", "food": "₹8K", "activities": "₹15K"}
            },
            "activities": ["River rafting", "Yoga", "Meditation", "Bungee jumping"],
            "description": "Spiritual healing and adventure in the Himalayas"
        },
        {
            "name": "Kerala Backwaters",
            "life_situations": ["newlywed", "family", "romantic"],
            "moods": ["romantic", "peaceful", "happy"],
            "budget_ranges": ["25k-50k", "50k-100k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "25k-50k": {"travel": "₹8K", "stay": "₹18K", "food": "₹10K", "activities": "₹14K"},
                "50k-100k": {"travel": "₹12K", "stay": "₹35K", "food": "₹20K", "activities": "₹33K"}
            },
            "activities": ["Houseboat cruise", "Ayurvedic spa", "Village tours", "Bird watching"],
            "description": "Romantic houseboats and serene backwaters"
        },
        {
            "name": "Manali (Himachal Pradesh)",
            "life_situations": ["heartbreak", "college_students", "adventure"],
            "moods": ["adventurous", "peaceful", "happy"],
            "budget_ranges": ["12k-25k", "25k-45k"],
            "best_seasons": ["april-june", "october-february"],
            "climate": ["snowy", "mild", "breezy"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹4K", "stay": "₹8K", "food": "₹5K", "activities": "₹8K"},
                "25k-45k": {"travel": "₹7K", "stay": "₹15K", "food": "₹10K", "activities": "₹13K"}
            },
            "activities": ["Trekking", "Paragliding", "Snow activities", "Cafe hopping"],
            "description": "Mountain therapy with adventure and peace"
        },
        {
            "name": "Udaipur (Rajasthan)",
            "life_situations": ["newlywed", "romantic", "family"],
            "moods": ["romantic", "royal", "peaceful"],
            "budget_ranges": ["20k-40k", "40k-80k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "20k-40k": {"travel": "₹6K", "stay": "₹15K", "food": "₹8K", "activities": "₹11K"},
                "40k-80k": {"travel": "₹10K", "stay": "₹30K", "food": "₹15K", "activities": "₹25K"}
            },
            "activities": ["Palace tours", "Lake boat rides", "Cultural shows", "Royal dining"],
            "description": "City of Lakes with royal romance"
        },
        {
            "name": "Kasol (Himachal Pradesh)",
            "life_situations": ["college_students", "heartbreak", "backpacker"],
            "moods": ["peaceful", "adventurous", "healing"],
            "budget_ranges": ["8k-18k", "18k-30k"],
            "best_seasons": ["march-june", "september-november"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "8k-18k": {"travel": "₹3K", "stay": "₹4K", "food": "₹3K", "activities": "₹8K"},
                "18k-30k": {"travel": "₹5K", "stay": "₹8K", "food": "₹6K", "activities": "₹11K"}
            },
            "activities": ["Trekking", "Israeli cafes", "Nature walks", "Photography"],
            "description": "Mini Israel in Himalayas for budget travelers"
        },
        # More Indian destinations
        {
            "name": "Hampi (Karnataka)",
            "life_situations": ["solo", "cultural", "adventure"],
            "moods": ["peaceful", "adventurous", "cultural"],
            "budget_ranges": ["8k-15k", "15k-25k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "8k-15k": {"travel": "₹3K", "stay": "₹3K", "food": "₹2K", "activities": "₹7K"},
                "15k-25k": {"travel": "₹5K", "stay": "₹6K", "food": "₹4K", "activities": "₹10K"}
            },
            "activities": ["Temple exploration", "Rock climbing", "Cycling", "Photography"],
            "description": "Ancient ruins and boulder landscapes"
        },
        {
            "name": "Darjeeling (West Bengal)",
            "life_situations": ["romantic", "family", "peaceful"],
            "moods": ["peaceful", "romantic", "happy"],
            "budget_ranges": ["12k-25k", "25k-40k"],
            "best_seasons": ["march-may", "october-december"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹4K", "stay": "₹8K", "food": "₹5K", "activities": "₹8K"},
                "25k-40k": {"travel": "₹6K", "stay": "₹15K", "food": "₹8K", "activities": "₹11K"}
            },
            "activities": ["Toy train", "Tea gardens", "Sunrise viewing", "Monastery visits"],
            "description": "Queen of Hills with tea gardens and mountain views"
        },
        {
            "name": "Andaman Islands",
            "life_situations": ["newlywed", "adventure", "friends"],
            "moods": ["adventurous", "romantic", "happy"],
            "budget_ranges": ["35k-60k", "60k-100k"],
            "best_seasons": ["october-may"],
            "climate": ["tropical", "sunny"],
            "budget_breakdown": {
                "35k-60k": {"travel": "₹15K", "stay": "₹18K", "food": "₹12K", "activities": "₹15K"},
                "60k-100k": {"travel": "₹25K", "stay": "₹30K", "food": "₹20K", "activities": "₹25K"}
            },
            "activities": ["Scuba diving", "Island hopping", "Beach relaxation", "Water sports"],
            "description": "Pristine islands with crystal clear waters"
        },
        {
            "name": "Pushkar (Rajasthan)",
            "life_situations": ["spiritual", "solo", "cultural"],
            "moods": ["peaceful", "spiritual", "cultural"],
            "budget_ranges": ["10k-20k", "20k-35k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "10k-20k": {"travel": "₹4K", "stay": "₹6K", "food": "₹4K", "activities": "₹6K"},
                "20k-35k": {"travel": "₹6K", "stay": "₹12K", "food": "₹7K", "activities": "₹10K"}
            },
            "activities": ["Camel safari", "Temple visits", "Lake walks", "Cultural shows"],
            "description": "Sacred city with desert charm"
        },
        {
            "name": "Munnar (Kerala)",
            "life_situations": ["newlywed", "romantic", "peaceful"],
            "moods": ["romantic", "peaceful", "happy"],
            "budget_ranges": ["18k-35k", "35k-60k"],
            "best_seasons": ["september-march"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "18k-35k": {"travel": "₹5K", "stay": "₹12K", "food": "₹8K", "activities": "₹10K"},
                "35k-60k": {"travel": "₹8K", "stay": "₹22K", "food": "₹15K", "activities": "₹15K"}
            },
            "activities": ["Tea plantation tours", "Trekking", "Boating", "Photography"],
            "description": "Hill station with tea gardens and misty mountains"
        },
        {
            "name": "Jaipur (Rajasthan)",
            "life_situations": ["family", "cultural", "friends"],
            "moods": ["cultural", "happy", "adventurous"],
            "budget_ranges": ["15k-30k", "30k-60k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹4K", "stay": "₹10K", "food": "₹6K", "activities": "₹10K"},
                "30k-60k": {"travel": "₹7K", "stay": "₹20K", "food": "₹12K", "activities": "₹21K"}
            },
            "activities": ["Palace tours", "Shopping", "Cultural shows", "Food tours"],
            "description": "Pink City with royal palaces and vibrant culture"
        },
        {
            "name": "Shimla (Himachal Pradesh)",
            "life_situations": ["family", "newlywed", "friends"],
            "moods": ["peaceful", "romantic", "happy"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["march-june", "december-february"],
            "climate": ["mild", "snowy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹5K", "stay": "₹10K", "food": "₹7K", "activities": "₹8K"},
                "30k-50k": {"travel": "₹8K", "stay": "₹18K", "food": "₹12K", "activities": "₹12K"}
            },
            "activities": ["Mall Road", "Toy train", "Ice skating", "Nature walks"],
            "description": "Queen of Hills with colonial charm"
        },
        {
            "name": "Varanasi (Uttar Pradesh)",
            "life_situations": ["spiritual", "solo", "cultural"],
            "moods": ["spiritual", "peaceful", "cultural", "depression"],
            "budget_ranges": ["8k-18k", "18k-30k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "8k-18k": {"travel": "₹3K", "stay": "₹5K", "food": "₹3K", "activities": "₹7K"},
                "18k-30k": {"travel": "₹5K", "stay": "₹10K", "food": "₹6K", "activities": "₹9K"}
            },
            "activities": ["Ganga Aarti", "Boat rides", "Temple visits", "Cultural tours"],
            "description": "Spiritual capital with ancient temples and ghats"
        },
        {
            "name": "Agra (Uttar Pradesh)",
            "life_situations": ["newlywed", "family", "cultural"],
            "moods": ["romantic", "cultural", "happy"],
            "budget_ranges": ["12k-25k", "25k-45k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹4K", "stay": "₹8K", "food": "₹5K", "activities": "₹8K"},
                "25k-45k": {"travel": "₹7K", "stay": "₹15K", "food": "₹10K", "activities": "₹13K"}
            },
            "activities": ["Taj Mahal", "Red Fort", "Mehtab Bagh", "Marble inlay work"],
            "description": "City of Taj Mahal and Mughal architecture"
        },
        {
            "name": "Coorg (Karnataka)",
            "life_situations": ["newlywed", "family", "peaceful"],
            "moods": ["peaceful", "romantic", "healing", "depression"],
            "budget_ranges": ["20k-40k", "40k-70k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "20k-40k": {"travel": "₹6K", "stay": "₹15K", "food": "₹8K", "activities": "₹11K"},
                "40k-70k": {"travel": "₹10K", "stay": "₹25K", "food": "₹15K", "activities": "₹20K"}
            },
            "activities": ["Coffee plantation tours", "Trekking", "River rafting", "Wildlife safari"],
            "description": "Scotland of India with coffee plantations"
        },
        {
            "name": "Mysore (Karnataka)",
            "life_situations": ["family", "cultural", "peaceful"],
            "moods": ["cultural", "peaceful", "happy"],
            "budget_ranges": ["12k-25k", "25k-40k"],
            "best_seasons": ["october-february"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹4K", "stay": "₹8K", "food": "₹5K", "activities": "₹8K"},
                "25k-40k": {"travel": "₹6K", "stay": "₹15K", "food": "₹8K", "activities": "₹11K"}
            },
            "activities": ["Palace tours", "Silk weaving", "Yoga classes", "Gardens"],
            "description": "City of Palaces with royal heritage"
        },
        {
            "name": "Alleppey (Kerala)",
            "life_situations": ["newlywed", "romantic", "peaceful"],
            "moods": ["romantic", "peaceful", "healing"],
            "budget_ranges": ["25k-50k", "50k-80k"],
            "best_seasons": ["november-february"],
            "climate": ["tropical", "breezy"],
            "budget_breakdown": {
                "25k-50k": {"travel": "₹7K", "stay": "₹20K", "food": "₹10K", "activities": "₹13K"},
                "50k-80k": {"travel": "₹12K", "stay": "₹35K", "food": "₹18K", "activities": "₹15K"}
            },
            "activities": ["Houseboat stay", "Backwater cruise", "Ayurveda", "Village tours"],
            "description": "Venice of East with serene backwaters"
        },
        {
            "name": "Nainital (Uttarakhand)",
            "life_situations": ["family", "newlywed", "friends"],
            "moods": ["peaceful", "romantic", "happy"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["march-june", "september-november"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹5K", "stay": "₹10K", "food": "₹7K", "activities": "₹8K"},
                "30k-50k": {"travel": "₹8K", "stay": "₹18K", "food": "₹12K", "activities": "₹12K"}
            },
            "activities": ["Boating", "Cable car", "Trekking", "Mall Road"],
            "description": "Lake city in the Himalayas"
        },
        {
            "name": "Mount Abu (Rajasthan)",
            "life_situations": ["family", "newlywed", "peaceful"],
            "moods": ["peaceful", "romantic", "healing"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["november-march"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹5K", "stay": "₹10K", "food": "₹7K", "activities": "₹8K"},
                "30k-50k": {"travel": "₹8K", "stay": "₹18K", "food": "₹12K", "activities": "₹12K"}
            },
            "activities": ["Dilwara Temples", "Sunset Point", "Boating", "Nature walks"],
            "description": "Only hill station in Rajasthan"
        },
        {
            "name": "Khajuraho (Madhya Pradesh)",
            "life_situations": ["cultural", "solo", "adventure"],
            "moods": ["cultural", "adventurous", "peaceful"],
            "budget_ranges": ["10k-20k", "20k-35k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "10k-20k": {"travel": "₹4K", "stay": "₹6K", "food": "₹4K", "activities": "₹6K"},
                "20k-35k": {"travel": "₹7K", "stay": "₹12K", "food": "₹7K", "activities": "₹9K"}
            },
            "activities": ["Temple tours", "Light & Sound show", "Cycling", "Photography"],
            "description": "UNESCO World Heritage temples"
        },
        {
            "name": "Amritsar (Punjab)",
            "life_situations": ["spiritual", "family", "cultural"],
            "moods": ["spiritual", "cultural", "peaceful"],
            "budget_ranges": ["10k-20k", "20k-35k"],
            "best_seasons": ["october-march"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "10k-20k": {"travel": "₹4K", "stay": "₹6K", "food": "₹4K", "activities": "₹6K"},
                "20k-35k": {"travel": "₹7K", "stay": "₹12K", "food": "₹7K", "activities": "₹9K"}
            },
            "activities": ["Golden Temple", "Wagah Border", "Jallianwala Bagh", "Food tours"],
            "description": "Holy city with Golden Temple"
        },
        {
            "name": "Jodhpur (Rajasthan)",
            "life_situations": ["cultural", "adventure", "friends"],
            "moods": ["cultural", "adventurous", "happy"],
            "budget_ranges": ["15k-30k", "30k-55k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹5K", "stay": "₹10K", "food": "₹6K", "activities": "₹9K"},
                "30k-55k": {"travel": "₹8K", "stay": "₹20K", "food": "₹12K", "activities": "₹15K"}
            },
            "activities": ["Mehrangarh Fort", "Blue city tour", "Desert safari", "Folk shows"],
            "description": "Blue City with magnificent fort"
        },
        {
            "name": "Pondicherry",
            "life_situations": ["solo", "peaceful", "cultural"],
            "moods": ["peaceful", "cultural", "healing"],
            "budget_ranges": ["12k-25k", "25k-45k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "breezy"],
            "budget_breakdown": {
                "12k-25k": {"travel": "₹4K", "stay": "₹8K", "food": "₹6K", "activities": "₹7K"},
                "25k-45k": {"travel": "₹7K", "stay": "₹15K", "food": "₹10K", "activities": "₹13K"}
            },
            "activities": ["French Quarter", "Auroville", "Beach walks", "Yoga"],
            "description": "French colonial charm by the sea"
        },
        {
            "name": "Leh Ladakh (Jammu & Kashmir)",
            "life_situations": ["adventure", "solo", "friends"],
            "moods": ["adventurous", "peaceful", "healing"],
            "budget_ranges": ["25k-50k", "50k-80k"],
            "best_seasons": ["may-september"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "25k-50k": {"travel": "₹10K", "stay": "₹15K", "food": "₹10K", "activities": "₹15K"},
                "50k-80k": {"travel": "₹18K", "stay": "₹25K", "food": "₹15K", "activities": "₹22K"}
            },
            "activities": ["Bike tours", "Monasteries", "Trekking", "Stargazing"],
            "description": "Land of high passes and Buddhist culture"
        },
        {
            "name": "Kanyakumari (Tamil Nadu)",
            "life_situations": ["spiritual", "solo", "peaceful"],
            "moods": ["spiritual", "peaceful", "healing"],
            "budget_ranges": ["10k-20k", "20k-35k"],
            "best_seasons": ["october-march"],
            "climate": ["sunny", "breezy"],
            "budget_breakdown": {
                "10k-20k": {"travel": "₹4K", "stay": "₹6K", "food": "₹4K", "activities": "₹6K"},
                "20k-35k": {"travel": "₹7K", "stay": "₹12K", "food": "₹7K", "activities": "₹9K"}
            },
            "activities": ["Sunrise viewing", "Temple visits", "Beach walks", "Vivekananda Rock"],
            "description": "Southernmost tip where three seas meet"
        },
        {
            "name": "Mahabaleshwar (Maharashtra)",
            "life_situations": ["family", "newlywed", "friends"],
            "moods": ["peaceful", "romantic", "happy"],
            "budget_ranges": ["15k-30k", "30k-50k"],
            "best_seasons": ["october-june"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "15k-30k": {"travel": "₹4K", "stay": "₹10K", "food": "₹7K", "activities": "₹9K"},
                "30k-50k": {"travel": "₹7K", "stay": "₹18K", "food": "₹12K", "activities": "₹13K"}
            },
            "activities": ["Strawberry farms", "Viewpoints", "Boating", "Horse riding"],
            "description": "Hill station famous for strawberries"
        },
        {
            "name": "Gangtok (Sikkim)",
            "life_situations": ["adventure", "peaceful", "solo"],
            "moods": ["adventurous", "peaceful", "healing"],
            "budget_ranges": ["18k-35k", "35k-60k"],
            "best_seasons": ["march-june", "september-december"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "18k-35k": {"travel": "₹8K", "stay": "₹12K", "food": "₹7K", "activities": "₹8K"},
                "35k-60k": {"travel": "₹15K", "stay": "₹20K", "food": "₹12K", "activities": "₹13K"}
            },
            "activities": ["Cable car", "Monasteries", "Trekking", "Local markets"],
            "description": "Gateway to Himalayas with Buddhist culture"
        }
    ],
    "international": [
        {
            "name": "Thailand",
            "life_situations": ["college_students", "friends", "adventure"],
            "moods": ["party", "adventurous", "happy"],
            "budget_ranges": ["50k-80k", "80k-150k"],
            "best_seasons": ["november-march", "june-september"],
            "climate": ["sunny", "tropical", "rainy"],
            "budget_breakdown": {
                "30k-60k": {"travel": "₹15K", "stay": "₹12K", "food": "₹8K", "activities": "₹25K"},
                "60k-100k": {"travel": "₹20K", "stay": "₹25K", "food": "₹15K", "activities": "₹40K"}
            },
            "activities": ["Island hopping", "Street food", "Nightlife", "Water sports"],
            "description": "Tropical paradise with vibrant culture"
        },
        {
            "name": "Switzerland",
            "life_situations": ["newlywed", "romantic", "luxury"],
            "moods": ["romantic", "peaceful", "adventurous"],
            "budget_ranges": ["150k-300k", "300k-500k"],
            "best_seasons": ["april-october"],
            "climate": ["mild", "snowy"],
            "budget_breakdown": {
                "150k-300k": {"travel": "₹80K", "stay": "₹100K", "food": "₹60K", "activities": "₹60K"},
                "300k-500k": {"travel": "₹120K", "stay": "₹180K", "food": "₹100K", "activities": "₹100K"}
            },
            "activities": ["Train rides", "Lake cruises", "Skiing", "Mountain hiking"],
            "description": "Alpine romance with stunning landscapes"
        },
        {
            "name": "Bali",
            "life_situations": ["heartbreak", "solo", "spiritual"],
            "moods": ["healing", "peaceful", "adventurous", "depression"],
            "budget_ranges": ["80k-150k", "150k-250k"],
            "best_seasons": ["april-october", "june-september"],
            "climate": ["tropical", "sunny", "rainy"],
            "budget_breakdown": {
                "40k-80k": {"travel": "₹20K", "stay": "₹20K", "food": "₹12K", "activities": "₹28K"},
                "80k-150k": {"travel": "₹30K", "stay": "₹40K", "food": "₹25K", "activities": "₹55K"}
            },
            "activities": ["Yoga retreats", "Temple visits", "Beach relaxation", "Volcano hiking"],
            "description": "Spiritual healing in tropical paradise"
        },
        {
            "name": "Japan",
            "life_situations": ["solo", "cultural", "peaceful"],
            "moods": ["peaceful", "cultural", "adventurous"],
            "budget_ranges": ["150k-250k", "250k-400k"],
            "best_seasons": ["march-may", "september-november"],
            "climate": ["mild", "seasonal"],
            "budget_breakdown": {
                "80k-150k": {"travel": "₹40K", "stay": "₹35K", "food": "₹30K", "activities": "₹45K"},
                "150k-250k": {"travel": "₹60K", "stay": "₹70K", "food": "₹50K", "activities": "₹70K"}
            },
            "activities": ["Temple visits", "Cherry blossoms", "Cultural experiences", "Hot springs"],
            "description": "Cultural immersion and inner peace"
        },
        {
            "name": "Singapore",
            "life_situations": ["family", "friends", "newlywed"],
            "moods": ["happy", "adventurous", "cultural"],
            "budget_ranges": ["60k-120k", "120k-200k"],
            "best_seasons": ["february-april", "july-september"],
            "climate": ["tropical", "sunny"],
            "budget_breakdown": {
                "60k-120k": {"travel": "₹25K", "stay": "₹40K", "food": "₹25K", "activities": "₹30K"},
                "120k-200k": {"travel": "₹40K", "stay": "₹70K", "food": "₹45K", "activities": "₹45K"}
            },
            "activities": ["Gardens by the Bay", "Universal Studios", "Food tours", "Shopping"],
            "description": "Modern city-state with diverse attractions"
        },
        {
            "name": "Dubai",
            "life_situations": ["luxury", "friends", "newlywed"],
            "moods": ["adventurous", "happy", "romantic"],
            "budget_ranges": ["80k-150k", "150k-300k"],
            "best_seasons": ["november-march"],
            "climate": ["sunny", "mild"],
            "budget_breakdown": {
                "80k-150k": {"travel": "₹30K", "stay": "₹50K", "food": "₹30K", "activities": "₹40K"},
                "150k-300k": {"travel": "₹50K", "stay": "₹100K", "food": "₹60K", "activities": "₹90K"}
            },
            "activities": ["Burj Khalifa", "Desert safari", "Shopping malls", "Luxury dining"],
            "description": "Luxury destination with modern attractions"
        },
        {
            "name": "Maldives",
            "life_situations": ["newlywed", "romantic", "luxury"],
            "moods": ["romantic", "peaceful", "healing"],
            "budget_ranges": ["100k-200k", "200k-500k"],
            "best_seasons": ["november-april"],
            "climate": ["tropical", "sunny"],
            "budget_breakdown": {
                "100k-200k": {"travel": "₹40K", "stay": "₹80K", "food": "₹40K", "activities": "₹40K"},
                "200k-500k": {"travel": "₹70K", "stay": "₹250K", "food": "₹80K", "activities": "₹100K"}
            },
            "activities": ["Water villas", "Snorkeling", "Spa treatments", "Sunset cruises"],
            "description": "Tropical paradise for romantic getaways"
        },
        {
            "name": "Nepal",
            "life_situations": ["adventure", "solo", "spiritual"],
            "moods": ["adventurous", "peaceful", "healing"],
            "budget_ranges": ["25k-50k", "50k-100k"],
            "best_seasons": ["september-november", "march-may"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "25k-50k": {"travel": "₹12K", "stay": "₹15K", "food": "₹8K", "activities": "₹15K"},
                "50k-100k": {"travel": "₹20K", "stay": "₹30K", "food": "₹20K", "activities": "₹30K"}
            },
            "activities": ["Trekking", "Temple visits", "Mountain views", "Cultural tours"],
            "description": "Himalayan adventure and spiritual journey"
        },
        {
            "name": "Sri Lanka",
            "life_situations": ["family", "cultural", "adventure"],
            "moods": ["cultural", "adventurous", "peaceful"],
            "budget_ranges": ["30k-60k", "60k-120k"],
            "best_seasons": ["december-march", "july-september"],
            "climate": ["tropical", "sunny"],
            "budget_breakdown": {
                "30k-60k": {"travel": "₹15K", "stay": "₹20K", "food": "₹10K", "activities": "₹15K"},
                "60k-120k": {"travel": "₹25K", "stay": "₹40K", "food": "₹25K", "activities": "₹30K"}
            },
            "activities": ["Tea plantations", "Wildlife safari", "Ancient temples", "Beach relaxation"],
            "description": "Island nation with rich culture and nature"
        },
        {
            "name": "Vietnam",
            "life_situations": ["adventure", "cultural", "friends"],
            "moods": ["adventurous", "cultural", "happy"],
            "budget_ranges": ["40k-80k", "80k-150k"],
            "best_seasons": ["february-april", "october-december"],
            "climate": ["tropical", "mild"],
            "budget_breakdown": {
                "40k-80k": {"travel": "₹20K", "stay": "₹25K", "food": "₹15K", "activities": "₹20K"},
                "80k-150k": {"travel": "₹35K", "stay": "₹50K", "food": "₹30K", "activities": "₹35K"}
            },
            "activities": ["Ha Long Bay cruise", "Street food tours", "Motorbike tours", "Cultural sites"],
            "description": "Southeast Asian adventure with rich history"
        },
        {
            "name": "Turkey",
            "life_situations": ["cultural", "romantic", "adventure"],
            "moods": ["cultural", "romantic", "adventurous"],
            "budget_ranges": ["60k-120k", "120k-200k"],
            "best_seasons": ["april-june", "september-november"],
            "climate": ["mild", "sunny"],
            "budget_breakdown": {
                "60k-120k": {"travel": "₹30K", "stay": "₹35K", "food": "₹25K", "activities": "₹30K"},
                "120k-200k": {"travel": "₹50K", "stay": "₹70K", "food": "₹40K", "activities": "₹40K"}
            },
            "activities": ["Hot air balloons", "Historical sites", "Turkish baths", "Bazaar shopping"],
            "description": "Bridge between Europe and Asia with rich culture"
        },
        {
            "name": "Malaysia",
            "life_situations": ["family", "friends", "cultural"],
            "moods": ["happy", "cultural", "adventurous"],
            "budget_ranges": ["35k-70k", "70k-130k"],
            "best_seasons": ["december-february", "june-august"],
            "climate": ["tropical", "sunny"],
            "budget_breakdown": {
                "35k-70k": {"travel": "₹18K", "stay": "₹25K", "food": "₹12K", "activities": "₹15K"},
                "70k-130k": {"travel": "₹30K", "stay": "₹50K", "food": "₹25K", "activities": "₹25K"}
            },
            "activities": ["Petronas Towers", "Food courts", "Island hopping", "Cultural diversity"],
            "description": "Multicultural destination with modern cities and nature"
        },
        {
            "name": "Bhutan",
            "life_situations": ["spiritual", "peaceful", "cultural"],
            "moods": ["peaceful", "spiritual", "healing"],
            "budget_ranges": ["80k-150k", "150k-250k"],
            "best_seasons": ["march-may", "september-november"],
            "climate": ["mild", "breezy"],
            "budget_breakdown": {
                "80k-150k": {"travel": "₹40K", "stay": "₹50K", "food": "₹30K", "activities": "₹30K"},
                "150k-250k": {"travel": "₹60K", "stay": "₹90K", "food": "₹50K", "activities": "₹50K"}
            },
            "activities": ["Monastery visits", "Trekking", "Cultural festivals", "Meditation retreats"],
            "description": "Last Shangri-La with pristine Buddhist culture"
        }
    ]
}

def get_recommendations(life_situation, mood, budget_range, season, climate, location_type):
    recommendations = []
    
    # Determine which destinations to search
    if location_type == "india":
        search_destinations = destinations_data["india"]
    elif location_type == "international":
        # Filter out low budget international options
        if budget_range in ["8k-25k", "25k-50k"]:
            search_destinations = []  # No international destinations for low budget
        else:
            search_destinations = destinations_data["international"]
    else:  # both
        if budget_range in ["8k-25k", "25k-50k"]:
            search_destinations = destinations_data["india"]  # Only India for low budget
        else:
            search_destinations = destinations_data["india"] + destinations_data["international"]
    
    for destination in search_destinations:
        score = 0
        
        # Check life situation match
        if life_situation in destination["life_situations"]:
            score += 3
        
        # Check mood match
        if mood in destination["moods"]:
            score += 3
        
        # Check budget range match
        if budget_range in destination["budget_ranges"]:
            score += 2
        
        # Check season match
        if season == "anytime" or season in destination["best_seasons"]:
            score += 1
        
        # Check climate match
        if climate in destination["climate"]:
            score += 1
        
        if score >= 4:  # Minimum threshold for recommendation
            recommendations.append({
                "destination": destination,
                "match_score": score
            })
    
    # Sort by match score
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)
    
    return recommendations[:10]  # Return top 10 recommendations