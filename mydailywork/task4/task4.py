import requests

def get_weather(city):
    API_KEY = "YOUR_API_KEY_HERE"  # Replace with your own API key
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    # Build request URL
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        description = data["weather"][0]["description"]

        print(f"\nWeather for {city.title()}:")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"💨 Wind Speed: {wind_speed} m/s")
        print(f"📝 Description: {description}")
    else:
        print("\n❌ City not found or invalid. Please try again.")

if __name__ == "__main__":
    city_name = input("Enter city name or zip code: ")
    get_weather(city_name)