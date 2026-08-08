import os
import speech_recognition as sr
import playsound
import pyttsx3

from brain import FridayBrain
from openai import OpenAI

engine = pyttsx3.init()

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is not set.")

client = OpenAI(api_key=api_key)

brain = FridayBrain(api_key)
lang = "en"


def speak(text):
    engine.say(text)
    engine.runAndWait()


def get_audio():
    r = sr.Recognizer()

    try:
        with sr.Microphone(device_index=0) as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source)

        said = r.recognize_google(audio)
        print("You said:", said)
        return said

    except Exception as e:
        print("Mic Error:", e)
        return ""


while True:
    text = get_audio()

    if "friday" in text.lower():
        print("Trigger detected.")

        reply = brain.think(text)
        print("FRIDAY:", reply)
        speak(reply)