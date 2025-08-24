import requests
from assistant import speak
from config import WEATHER_API_KEY

def get_weather(city_name=None):
    """Fetch current weather for a city"""
    if city_name is None:
        speak("Please tell me the city name")
        from assistant import takeCommand
        city_name = takeCommand()

    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city_name}&appid={WEATHER_API_KEY}&units=metric"

    try:
        response = requests.get(complete_url)
        data = response.json()

        if data["cod"] != "404":
            main = data["main"]
            weather = data["weather"][0]

            temp = main["temp"]
            pressure = main["pressure"]
            humidity = main["humidity"]
            description = weather["description"]

            speak(f"Current temperature in {city_name} is {temp}°C")
            speak(f"Atmospheric pressure is {pressure} hPa")
            speak(f"Humidity is {humidity}%")
            speak(f"Weather description: {description}")

            print(f"Temperature: {temp}°C")
            print(f"Pressure: {pressure} hPa")
            print(f"Humidity: {humidity}%")
            print(f"Description: {description}")
        else:
            speak("City not found. Please check the name.")
    except Exception as e:
        print(e)
        speak("Sorry, I am unable to get the weather right now.")
