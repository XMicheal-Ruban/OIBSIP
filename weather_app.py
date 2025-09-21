
import requests
import json
from datetime import datetime

class WeatherApp:
    def __init__(self, api_key=None):
        # You'll need to get a free API key from OpenWeatherMap
        self.api_key = api_key or "your_api_key_here"
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "http://api.openweathermap.org/data/2.5/forecast"

    def get_weather_by_city(self, city_name):
        """Get current weather for a city"""
        params = {
            'q': city_name,
            'appid': self.api_key,
            'units': 'metric'  # Use Celsius
        }

        try:
            response = requests.get(self.base_url, params=params)
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 401:
                return {"error": "Invalid API key. Please get a free key from openweathermap.org"}
            elif response.status_code == 404:
                return {"error": f"City '{city_name}' not found"}
            else:
                return {"error": f"Error {response.status_code}: {response.text}"}
        except requests.RequestException as e:
            return {"error": f"Network error: {str(e)}"}

    def get_weather_by_coordinates(self, lat, lon):
        """Get weather by latitude and longitude"""
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': 'metric'
        }

        try:
            response = requests.get(self.base_url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Error {response.status_code}: {response.text}"}
        except requests.RequestException as e:
            return {"error": f"Network error: {str(e)}"}

    def format_weather_data(self, weather_data):
        """Format weather data for display"""
        if "error" in weather_data:
            return weather_data["error"]

        try:
            city = weather_data['name']
            country = weather_data['sys']['country']
            temp = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            humidity = weather_data['main']['humidity']
            pressure = weather_data['main']['pressure']
            description = weather_data['weather'][0]['description'].title()
            wind_speed = weather_data['wind']['speed']

            # Convert wind speed from m/s to km/h
            wind_kmh = wind_speed * 3.6

            sunrise = datetime.fromtimestamp(weather_data['sys']['sunrise'])
            sunset = datetime.fromtimestamp(weather_data['sys']['sunset'])

            weather_report = f"""
┌─────────────────────────────────────┐
│           Weather Report            │
├─────────────────────────────────────┤
│ Location: {city}, {country:<20} │
│ Description: {description:<18} │
│                                     │
│ Temperature: {temp:.1f}°C             │
│ Feels Like: {feels_like:.1f}°C              │
│ Humidity: {humidity}%                  │
│ Pressure: {pressure} hPa             │
│ Wind Speed: {wind_kmh:.1f} km/h          │
│                                     │
│ Sunrise: {sunrise.strftime('%H:%M')}                    │
│ Sunset: {sunset.strftime('%H:%M')}                     │
└─────────────────────────────────────┘
            """
            return weather_report

        except KeyError as e:
            return f"Error parsing weather data: {str(e)}"

    def get_5_day_forecast(self, city_name):
        """Get 5-day weather forecast"""
        params = {
            'q': city_name,
            'appid': self.api_key,
            'units': 'metric'
        }

        try:
            response = requests.get(self.forecast_url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Error {response.status_code}: {response.text}"}
        except requests.RequestException as e:
            return {"error": f"Network error: {str(e)}"}

# Demo version without API key (uses mock data)
class WeatherAppDemo(WeatherApp):
    def __init__(self):
        super().__init__()
        self.mock_data = {
            'london': {
                'name': 'London',
                'sys': {'country': 'GB', 'sunrise': 1632297600, 'sunset': 1632340800},
                'main': {'temp': 18.5, 'feels_like': 17.2, 'humidity': 72, 'pressure': 1013},
                'weather': [{'description': 'partly cloudy'}],
                'wind': {'speed': 3.2}
            },
            'new york': {
                'name': 'New York',
                'sys': {'country': 'US', 'sunrise': 1632308400, 'sunset': 1632351600},
                'main': {'temp': 22.1, 'feels_like': 21.8, 'humidity': 65, 'pressure': 1019},
                'weather': [{'description': 'clear sky'}],
                'wind': {'speed': 2.8}
            },
            'mumbai': {
                'name': 'Mumbai',
                'sys': {'country': 'IN', 'sunrise': 1632277800, 'sunset': 1632321000},
                'main': {'temp': 28.5, 'feels_like': 32.1, 'humidity': 78, 'pressure': 1008},
                'weather': [{'description': 'light rain'}],
                'wind': {'speed': 4.1}
            }
        }

    def get_weather_by_city(self, city_name):
        """Get mock weather data"""
        city_lower = city_name.lower()
        if city_lower in self.mock_data:
            return self.mock_data[city_lower]
        else:
            return {"error": f"Demo data not available for {city_name}. Try: London, New York, or Mumbai"}

def main():
    print("=== Weather App ===")
    print("Note: This demo uses mock data. For real data, get a free API key from openweathermap.org")
    print()

    # Use demo version
    weather_app = WeatherAppDemo()

    while True:
        print("\nOptions:")
        print("1. Get weather by city name")
        print("2. Available demo cities")
        print("3. Setup with real API key")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == '1':
            city = input("Enter city name: ").strip()
            if city:
                weather_data = weather_app.get_weather_by_city(city)
                result = weather_app.format_weather_data(weather_data)
                print(result)

        elif choice == '2':
            print("\nAvailable demo cities:")
            print("- London")
            print("- New York") 
            print("- Mumbai")

        elif choice == '3':
            api_key = input("Enter your OpenWeatherMap API key: ").strip()
            if api_key:
                weather_app = WeatherApp(api_key)
                print("API key set! You can now get real weather data.")
            else:
                print("No API key provided.")

        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
