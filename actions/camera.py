import cv2
from assistant import speak

def take_photo():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    if ret:
        filename = "photo.jpg"
        cv2.imwrite(filename, frame)
        speak("Photo captured and saved as photo.jpg")
    else:
        speak("Sorry, I could not access the camera.")
    cam.release()
