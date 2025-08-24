import pyttsx3
import speech_recognition as sr
import datetime
import time
from config import USER_NAME
from config import ASSISTANT_NAME
from assistant import speak

# Text-to-Speech
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_name():
    """Speak the assistant's name"""
    speak(f"My name is {ASSISTANT_NAME}")
    return ASSISTANT_NAME


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak(f"Good Morning {USER_NAME}!")
    elif hour < 18:
        speak(f"Good Afternoon {USER_NAME}!")
    else:
        speak(f"Good Evening {USER_NAME}!")
    speak("I am your Personal Virtual Assistant. How may I help you?")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please...")
        return "None"
    return query.lower()
