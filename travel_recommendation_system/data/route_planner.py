class RoutePlanner:
    def __init__(self):
        self.major_cities = {
            'Chennai': {'state': 'Tamil Nadu', 'airport': 'MAA', 'railway': 'MAS'},
            'Mumbai': {'state': 'Maharashtra', 'airport': 'BOM', 'railway': 'CSTM'},
            'Delhi': {'state': 'Delhi', 'airport': 'DEL', 'railway': 'NDLS'},
            'Bangalore': {'state': 'Karnataka', 'airport': 'BLR', 'railway': 'SBC'},
            'Kolkata': {'state': 'West Bengal', 'airport': 'CCU', 'railway': 'HWH'},
            'Hyderabad': {'state': 'Telangana', 'airport': 'HYD', 'railway': 'SC'},
            'Pune': {'state': 'Maharashtra', 'airport': 'PNQ', 'railway': 'PUNE'},
            'Ahmedabad': {'state': 'Gujarat', 'airport': 'AMD', 'railway': 'ADI'}
        }
        
        self.destination_routes = {
            'Goa': {
                'nearest_airport': 'Goa (GOI)',
                'nearest_railway': 'Madgaon (MAO)',
                'from_chennai': {
                    'flight': {'duration': '1h 30m', 'cost': '₹4K-8K', 'frequency': 'Daily'},
                    'train': {'duration': '12h', 'cost': '₹1K-3K', 'route': 'Chennai → Madgaon'},
                    'bus': {'duration': '14h', 'cost': '₹800-1.5K', 'route': 'Chennai → Panaji'},
                    'car': {'duration': '12h', 'cost': '₹3K-5K', 'route': 'Chennai → Goa (Self Drive)'},
                    'bike': {'duration': '14h', 'cost': '₹1K-2K', 'route': 'Chennai → Goa (Bike Trip)'}
                },
                'from_mumbai': {
                    'flight': {'duration': '1h 15m', 'cost': '₹3K-6K', 'frequency': 'Daily'},
                    'train': {'duration': '8h', 'cost': '₹800-2K', 'route': 'Mumbai → Madgaon'},
                    'bus': {'duration': '10h', 'cost': '₹600-1K', 'route': 'Mumbai → Panaji'},
                    'car': {'duration': '8h', 'cost': '₹2K-3K', 'route': 'Mumbai → Goa (Self Drive)'},
                    'bike': {'duration': '10h', 'cost': '₹800-1.5K', 'route': 'Mumbai → Goa (Bike Trip)'}
                },
                'from_delhi': {
                    'flight': {'duration': '2h 30m', 'cost': '₹5K-10K', 'frequency': 'Daily'},
                    'train': {'duration': '24h', 'cost': '₹2K-5K', 'route': 'Delhi → Madgaon'},
                    'bus': {'duration': '28h', 'cost': '₹1.5K-2.5K', 'route': 'Delhi → Panaji'},
                    'car': {'duration': '20h', 'cost': '₹6K-10K', 'route': 'Delhi → Goa (Self Drive)'},
                    'bike': {'duration': '24h', 'cost': '₹3K-5K', 'route': 'Delhi → Goa (Bike Trip)'}
                }
            },
            'Manali (Himachal Pradesh)': {
                'nearest_airport': 'Kullu (KUU) / Delhi (DEL)',
                'nearest_railway': 'Chandigarh / Delhi',
                'from_chennai': {
                    'flight_bus': {'duration': '5h', 'cost': '₹8K-15K', 'route': 'Chennai → Delhi → Bus to Manali'},
                    'train_bus': {'duration': '40h', 'cost': '₹3K-6K', 'route': 'Chennai → Delhi → Bus to Manali'},
                    'bus': {'duration': '48h', 'cost': '₹2K-4K', 'route': 'Chennai → Delhi → Manali'},
                    'car': {'duration': '36h', 'cost': '₹8K-12K', 'route': 'Chennai → Delhi → Manali (Self Drive)'},
                    'bike': {'duration': '40h', 'cost': '₹4K-7K', 'route': 'Chennai → Delhi → Manali (Bike Trip)'}
                },
                'from_delhi': {
                    'bus': {'duration': '12h', 'cost': '₹800-1.5K', 'route': 'Delhi → Manali (Volvo)'},
                    'car': {'duration': '8h', 'cost': '₹3K-5K', 'route': 'Delhi → Manali (Self Drive)'},
                    'bike': {'duration': '10h', 'cost': '₹1.5K-3K', 'route': 'Delhi → Manali (Bike Trip)'},
                    'flight_bus': {'duration': '3h', 'cost': '₹5K-8K', 'route': 'Delhi → Kullu → Manali'}
                }
            },
            'Kerala Backwaters': {
                'nearest_airport': 'Kochi (COK)',
                'nearest_railway': 'Alappuzha / Kottayam',
                'from_chennai': {
                    'flight': {'duration': '1h 15m', 'cost': '₹4K-8K', 'frequency': 'Daily'},
                    'train': {'duration': '10h', 'cost': '₹1K-3K', 'route': 'Chennai → Alappuzha'},
                    'bus': {'duration': '12h', 'cost': '₹800-1.5K', 'route': 'Chennai → Alleppey'}
                },
                'from_mumbai': {
                    'flight': {'duration': '1h 45m', 'cost': '₹5K-9K', 'frequency': 'Daily'},
                    'train': {'duration': '18h', 'cost': '₹2K-4K', 'route': 'Mumbai → Kottayam'},
                    'bus': {'duration': '20h', 'cost': '₹1.5K-2.5K', 'route': 'Mumbai → Alleppey'}
                }
            },
            'Rishikesh (Uttarakhand)': {
                'nearest_airport': 'Dehradun (DED)',
                'nearest_railway': 'Haridwar',
                'from_chennai': {
                    'flight_taxi': {'duration': '4h', 'cost': '₹8K-12K', 'route': 'Chennai → Delhi → Taxi to Rishikesh'},
                    'train_taxi': {'duration': '36h', 'cost': '₹3K-5K', 'route': 'Chennai → Haridwar → Taxi'},
                },
                'from_delhi': {
                    'bus': {'duration': '6h', 'cost': '₹500-1K', 'route': 'Delhi → Rishikesh'},
                    'train_taxi': {'duration': '8h', 'cost': '₹1K-2K', 'route': 'Delhi → Haridwar → Taxi'},
                    'car': {'duration': '5h', 'cost': '₹2K-3K', 'route': 'Delhi → Rishikesh (Self Drive)'}
                }
            },
            'Udaipur (Rajasthan)': {
                'nearest_airport': 'Udaipur (UDR)',
                'nearest_railway': 'Udaipur City',
                'from_chennai': {
                    'flight': {'duration': '2h', 'cost': '₹6K-12K', 'frequency': 'Daily'},
                    'train': {'duration': '24h', 'cost': '₹2K-4K', 'route': 'Chennai → Udaipur'},
                },
                'from_mumbai': {
                    'flight': {'duration': '1h 30m', 'cost': '₹4K-8K', 'frequency': 'Daily'},
                    'train': {'duration': '16h', 'cost': '₹1.5K-3K', 'route': 'Mumbai → Udaipur'},
                }
            }
        }
    
    def get_routes(self, destination, user_location='Chennai'):
        if destination in self.destination_routes:
            routes = self.destination_routes[destination]
            user_key = f'from_{user_location.lower()}'
            
            if user_key in routes:
                return {
                    'destination': destination,
                    'user_location': user_location,
                    'airport_info': routes.get('nearest_airport'),
                    'railway_info': routes.get('nearest_railway'),
                    'routes': routes[user_key]
                }
        
        return self.get_generic_route(destination, user_location)
    
    def get_generic_route(self, destination, user_location):
        # Generic route for destinations not in detailed list
        base_routes = {
            'train': {'duration': '8-24h', 'cost': '₹1K-4K', 'route': f'{user_location} → {destination}'},
            'bus': {'duration': '10-28h', 'cost': '₹800-3K', 'route': f'{user_location} → {destination}'},
            'car': {'duration': '6-20h', 'cost': '₹3K-8K', 'route': f'{user_location} → {destination} (Self Drive)'},
            'bike': {'duration': '8-24h', 'cost': '₹1.5K-4K', 'route': f'{user_location} → {destination} (Bike Trip)'}
        }
        
        return {
            'destination': destination,
            'user_location': user_location,
            'routes': base_routes
        }
    
    def get_all_major_cities(self):
        return list(self.major_cities.keys())

route_planner = RoutePlanner()