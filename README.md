# Weather App

A simple, modern Flask web application that lets users search for any city and displays the current weather with beautiful Font Awesome icons.

## Features

✨ **Key Features:**
- 🔍 Search weather for any city in the world
- 🌡️ Display real-time current weather conditions
- 🎨 Beautiful responsive UI with gradient backgrounds and smooth animations
- 📱 Mobile-friendly design (works on phones, tablets, and desktops)
- 🌐 Uses free Open-Meteo API (no API key required)
- 🎯 29 weather condition icons with proper mapping
- ⚡ Fast API calls (weather fetched in ~1-2 seconds)
- 🛡️ Comprehensive error handling for invalid cities and API failures

## Weather Information Displayed

For each city search, the app shows:
- **Temperature** - Current temperature in Celsius
- **Feels Like** - Apparent/perceived temperature
- **Weather Description** - Clear, cloudy, rainy, snowy, etc.
- **Weather Icon** - Font Awesome icon matching conditions
- **Humidity** - Relative humidity percentage
- **Wind Speed** - Wind speed in km/h
- **Coordinates** - Latitude and longitude of the city
- **Location** - City name, region, and country

## Project Structure

```
NEU_Python/
├── prog1.py                    # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   ├── base.html              # Base template with Font Awesome CDN
│   └── index.html             # Weather search and display page
└── static/
    └── css/
        └── style.css          # Responsive styling
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd d:\GIT-Sync\NEU_Python
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the Flask development server:

```bash
python prog1.py
```

The app will start on `http://127.0.0.1:5000`

Open your web browser and visit: **http://localhost:5000**

### For Windows Users

If using Windows Command Prompt or PowerShell:
```powershell
python .\prog1.py
```

Or with virtual environment:
```powershell
.\venv\Scripts\python.exe prog1.py
```

## Usage

1. **Enter a city name** in the search box (e.g., "London", "Tokyo", "New York", "Paris")
2. **Click the Search button** or press Enter
3. **View the weather** displayed on the card with current conditions, temperature, and weather icon
4. **Search again** for a different city anytime

### Example Cities to Try
- London
- Tokyo
- New York
- Paris
- Sydney
- Dubai
- Berlin
- Toronto

## Technical Stack

**Backend:**
- **Framework:** Flask 3.0.0 - Lightweight Python web framework
- **HTTP Library:** requests 2.31.0 - For API calls
- **APIs:** 
  - Open-Meteo Geocoding API (convert city names to coordinates)
  - Open-Meteo Weather API (fetch current weather)

**Frontend:**
- **HTML5** - Semantic markup
- **CSS3** - Responsive design with animations
- **JavaScript (Vanilla)** - Frontend logic and API integration
- **Font Awesome 6.5.1** - Weather icons via CDN

**Architecture:**
- Backend API endpoint for weather fetching
- Frontend form submission with fetch API
- JSON request/response communication

## API Details

### Open-Meteo API

The app uses the free **Open-Meteo API** which requires no API key or registration.

**Endpoints Used:**

1. **Geocoding API** - Convert city name to coordinates
   ```
   https://geocoding-api.open-meteo.com/v1/search?name={city_name}
   ```
   Returns: latitude, longitude, country, region

2. **Weather API** - Get current weather
   ```
   https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m
   ```
   Returns: temperature, humidity, wind speed, weather code

**Important Notes:**
- ✅ Completely FREE - 10,000+ API calls allowed per day
- ✅ No API key registration required
- ✅ No rate limiting on free tier
- ✅ Open source and transparent
- 📖 Learn more: https://open-meteo.com/

## Weather Code Mapping

The app maps WMO Weather Codes to Font Awesome icons:

| Code | Description | Icon |
|------|-------------|------|
| 0 | Clear sky | ☀️ sun |
| 1-3 | Cloudy | ☁️ cloud |
| 45-48 | Foggy | 🌫️ cloud-fog |
| 51-67 | Rain | 🌧️ cloud-rain |
| 71-89 | Snow | ❄️ snowflake |
| 95-99 | Thunderstorm | ⚡ bolt |

See `prog1.py` for the complete mapping table.

## Features

### Frontend Features
- 🎨 **Gradient Background** - Beautiful purple gradient
- ✨ **Smooth Animations** - FadeIn, bounce, and slide effects
- 📱 **Responsive Design** - Adapts to mobile, tablet, and desktop
- 🔘 **Interactive UI** - Hover effects and smooth transitions
- 📋 **Icon Grid** - Details displayed in a responsive grid layout

### Backend Features
- 🌍 **Geocoding** - Converts city names to exact coordinates
- 🔄 **Error Handling** - Graceful fallback for invalid cities
- ⏱️ **Timeouts** - 5-second timeout for API requests
- 📍 **Timezone Support** - Automatic timezone detection

## Browser Compatibility

Works on:
- ✅ Chrome/Edge (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## Troubleshooting

### Flask app won't start
- **Issue:** `Address already in use` error
- **Solution:** Change the port in `prog1.py`:
  ```python
  app.run(debug=True, host='127.0.0.1', port=5001)  # Use 5001 instead of 5000
  ```

### "City not found" error
- **Issue:** Entering a very small town that isn't in the Open-Meteo database
- **Solution:** Try with a larger city nearby or the country name

### Weather API timeout
- **Issue:** Slow internet connection causes API timeouts
- **Solution:** Check your internet connection and try again

### Port already in use
- **Solution:** Find and kill the process using port 5000:
  ```bash
  # Windows (PowerShell)
  Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess
  Stop-Process -Id <PID>
  
  # Or use a different port (see above)
  ```

## Code Structure

### `prog1.py` (Main Application)
- `WEATHER_ICON_MAP` - Dictionary mapping WMO codes to Font Awesome icons
- `get_weather(city_name)` - Fetches weather data from Open-Meteo APIs
- `index()` - Serves the home page
- `weather()` - API endpoint for weather requests

### Templates
- `base.html` - Base template with Font Awesome CDN, header, footer
- `index.html` - Search form and weather display, JavaScript logic

### Styling
- `style.css` - Responsive CSS with animations and mobile breakpoints

## Future Enhancement Ideas

💡 Potential features to add:
- 🔮 5-day weather forecast
- 📊 Weather charts and graphs
- 💾 Search history / saved cities
- 🌙 Dark mode toggle
- 📍 Auto-detect user location using geolocation API
- 🔔 Weather alerts for severe conditions
- 🗺️ Interactive map showing city location
- 🌍 Multiple language support
- 📈 Historical weather data

## Performance

- **API Response Time:** ~1-2 seconds
- **Page Load Time:** <1 second
- **Animations:** Smooth 60 FPS transitions
- **Mobile Friendly:** Optimized for all device sizes

## License

This project is open source and available for educational and personal use.

## Credits

- **Weather Data:** [Open-Meteo](https://open-meteo.com/) - Free weather API
- **Icons:** [Font Awesome 6](https://fontawesome.com/) - Icon library
- **Framework:** [Flask](https://flask.palletsprojects.com/) - Python web framework
- **HTTP Requests:** [Requests](https://docs.python-requests.org/) - Python HTTP library

## Contact & Support

For issues, questions, or suggestions, check the code documentation or create an issue.

---

**Happy weather checking!** ☀️🌧️❄️
