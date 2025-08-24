import ctypes
from config import WALLPAPER_PATH
from assistant import speak

def change_wallpaper():
    try:
        ctypes.windll.user32.SystemParametersInfoW(20, 0, WALLPAPER_PATH, 0)
        speak("Wallpaper changed successfully")
    except:
        speak("Failed to change wallpaper")
