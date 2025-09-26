import speech_recognition as sr      # Speech to text
import pyttsx3                      # Text to speech
import random                       # Random choices, jokes, etc.
import os                           # OS operations
import pyaudio                      # Microphone audio stream

import datetime                     # Date and time operations
import webbrowser                   # Open websites in browser
import requests                     # Make HTTP requests to APIs
import json                         # Handle JSON data
import subprocess                   # Run external applications
from math import sin                # For sine wave animation

from modules.weather import get_weather
from modules.news import get_news
from modules.calendar import get_calendar_events
from modules.email import read_emails
from ursina import Ursina, Entity, Text, Button, camera, color, application, window
from ursina import time
import threading


# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for your command...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5)
        except Exception as e:
            print("Microphone error:", e)
            return ""
    try:
        print("Recognizing...")
        user_input = recognizer.recognize_google(audio)
        print(f"You said: {user_input}")
        return user_input.lower()
    except Exception as e:
        print("Recognition error:", e)
        return ""

def run_aana():
    speak("Hello, I am Aana! How can I help you today?")
    while True:
        command = listen()
        if 'weather' in command:
            response = get_weather()
            speak(response)
        elif 'news' in command:
            response = get_news()
            speak(response)
        elif 'calendar' in command:
            response = get_calendar_events()
            speak(response)
        elif 'email' in command or 'mail' in command:
            response = read_emails()
            speak(response)
        elif 'open youtube' in command:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
        elif 'stop' in command or 'bye' in command:
            speak("Goodbye! Have a great day!")
            break
        elif command:
            speak("Sorry, I don't understand that command yet.")
        else:
            speak("I didn't hear any command. Please try again.")
    # Remove application.run() and application.quit() from here!

from ursina.shaders import lit_with_shadows_shader
from ursina.lights import PointLight, AmbientLight

app = Ursina()

window.title = 'Aana 3D Visual (Jarvis Style)'
window.borderless = False
window.size = (600, 600)
window.color = color.black

# Create a glowing orb
orb = Entity(
    model='sphere',
    color=color.azure,
    scale=2,
    position=(0,0,0),
    shader=lit_with_shadows_shader
)

light = PointLight(parent=orb, y=2, z=3, color=color.cyan)
ambient = AmbientLight(color=color.rgba(100,200,255,0.2))

def update():
    orb.rotation_y += 60 * time.dt
    orb.scale = 2 + 0.1 * sin(time.time() * 3)  # Pulsate

def start_ursina():
    app.run()

if __name__ == '__main__':
    # Run assistant logic in a thread
    assistant_thread = threading.Thread(target=run_aana)
    assistant_thread.daemon = True
    assistant_thread.start()
    # Run Ursina visual in the main thread
    app.run()
