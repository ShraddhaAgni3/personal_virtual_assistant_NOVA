import requests
from assistant import speak
from config import NEWS_API_KEY

def latest_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url)
        articles = response.json()["articles"][:5]
        speak("Here are the top news headlines")
        for i, article in enumerate(articles, 1):
            speak(f"News {i}: {article['title']}")
    except Exception:
        speak("Sorry, I was unable to fetch the news.")
