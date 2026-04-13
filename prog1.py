from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

# WMO Weather Code to Font Awesome icon mapping
WEATHER_ICON_MAP = {
    0: ('sun', 'Clear sky'),
    1: ('cloud-sun', 'Mainly clear'),
    2: ('cloud-sun', 'Partly cloudy'),
    3: ('cloud', 'Overcast'),
    45: ('cloud-fog', 'Foggy'),
    48: ('cloud-fog', 'Depositing rime fog'),
    51: ('cloud-rain', 'Light drizzle'),
    53: ('cloud-rain', 'Moderate drizzle'),
    55: ('cloud-rain', 'Dense drizzle'),
    61: ('cloud-rain', 'Slight rain'),
    63: ('cloud-rain', 'Moderate rain'),
    65: ('cloud-rain', 'Heavy rain'),
    71: ('snowflake', 'Slight snow'),
    73: ('snowflake', 'Moderate snow'),
    75: ('snowflake', 'Heavy snow'),
    77: ('snowflake', 'Snow grains'),
    80: ('cloud-rain', 'Slight rain showers'),
    81: ('cloud-rain', 'Moderate rain showers'),
    82: ('cloud-rain', 'Violent rain showers'),
    85: ('snowflake', 'Slight snow showers'),
    86: ('snowflake', 'Heavy snow showers'),
    95: ('bolt', 'Thunderstorm'),
    96: ('bolt', 'Thunderstorm with slight hail'),
    99: ('bolt', 'Thunderstorm with heavy hail'),
}

def get_weather(city_name):
    """
    Fetch weather data for a given city.
    Returns a dict with weather info or error message.
    """
    try:
        # Geocode city name to get coordinates
        geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
        geocoding_params = {
            "name": city_name,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        
        geo_response = requests.get(geocoding_url, params=geocoding_params, timeout=5)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        
        # Check if city was found
        if not geo_data.get('results') or len(geo_data['results']) == 0:
            return {'error': f'City "{city_name}" not found. Please try another search.'}
        
        # Get coordinates from first result
        result = geo_data['results'][0]
        latitude = result['latitude']
        longitude = result['longitude']
        country = result.get('country', 'Unknown')
        admin1 = result.get('admin1', '')
        
        # Fetch weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
            "timezone": "auto"
        }
        
        weather_response = requests.get(weather_url, params=weather_params, timeout=5)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
        
        # Extract current weather
        current = weather_data['current']
        weather_code = current['weather_code']
        icon_name, description = WEATHER_ICON_MAP.get(weather_code, ('cloud', 'Unknown'))
        
        return {
            'success': True,
            'city': city_name,
            'country': country,
            'region': admin1,
            'temperature': round(current['temperature_2m'], 1),
            'feels_like': round(current['apparent_temperature'], 1),
            'humidity': current['relative_humidity_2m'],
            'wind_speed': round(current['wind_speed_10m'], 1),
            'weather_code': weather_code,
            'icon': icon_name,
            'description': description,
            'timezone': weather_data.get('timezone', 'Auto'),
            'latitude': latitude,
            'longitude': longitude
        }
    
    except requests.exceptions.Timeout:
        return {'error': 'Request timed out. Please try again.'}
    except requests.exceptions.RequestException as e:
        return {'error': f'Failed to fetch weather data. Please try again.'}
    except Exception as e:
        return {'error': 'An unexpected error occurred. Please try again.'}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    """API endpoint to fetch weather for a city."""
    data = request.get_json()
    city = data.get('city', '').strip()
    
    if not city:
        return jsonify({'error': 'Please enter a city name.'}), 400
    
    weather_info = get_weather(city)
    
    if 'error' in weather_info:
        return jsonify(weather_info), 400
    
    return jsonify(weather_info), 200

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
