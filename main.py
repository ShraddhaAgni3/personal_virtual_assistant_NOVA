from assistant import wishMe, takeCommand, speak
from actions import music, camera, wallpaper, news
import wikipedia
import webbrowser
import os
from actions import weather
from assistant import get_name
# Inside main loop

def main():
    wishMe()
    while True:
        query = takeCommand()
        
        if "wikipedia" in query:
            speak("Searching Wikipedia...")
            results = wikipedia.summary(query.replace("wikipedia",""), sentences=2)
            speak(results)
        
        elif "play music" in query:
            music.play_music()
        
        elif "take photo" in query or "camera" in query:
            camera.take_photo()

        elif "your name" in query or "who are you" in query:
            get_name()
        
        elif "change wallpaper" in query:
            wallpaper.change_wallpaper()
        
        elif "news" in query:
            news.latest_news()
        elif "weather" in query:
            weather.get_weather()
        
        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")
        
        elif "exit" in query or "quit" in query:
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()
