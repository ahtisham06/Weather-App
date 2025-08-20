import requests

def get_weather(api_key, city_name):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        temp = data['main']['temp']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        print(f"\n📍 Weather in {city_name.capitalize()}:")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"☁️ Description: {description}")
        print(f"💧 Humidity: {humidity}%")
        print(f"💨 Wind Speed: {wind_speed} m/s")

    except requests.exceptions.HTTPError:
        print("\n❌ City not found or invalid API key.")
    except Exception as e:
        print(f"\n⚠️ An error occurred: {e}")

if __name__ == "__main__":
    print("===== 🌦️ Welcome to the Weather App =====")
    api_key = input("🔑 Enter your OpenWeatherMap API key: ")
    city_name = input("🏙️ Enter the city name: ")
    get_weather(api_key, city_name)

