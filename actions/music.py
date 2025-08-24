import os
import random
from config import MUSIC_DIR
from assistant import speak

def play_music():
    songs = os.listdir(MUSIC_DIR)
    if songs:
        song = random.choice(songs)
        os.startfile(os.path.join(MUSIC_DIR, song))
        speak(f"Playing {song}")
    else:
        speak("No songs found in your Music folder.")
