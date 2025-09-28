import speech_recognition as sr
import pyttsx3
import time
import webbrowser
import os
import datetime
import wikipedia
import psutil
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import musiclibrary

# TTS & Recognizer
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print(f"🔊 Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def play_song(song_name):
    song_name_lower = song_name.lower()
    if song_name_lower in musiclibrary.music:
        link = musiclibrary.music[song_name_lower]
        speak(f"Playing {song_name} from library")
        webbrowser.open(link)
    else:
        speak(f"Playing {song_name} on YouTube")
        try:
            service = Service("msedgedriver.exe")
            options = webdriver.EdgeOptions()
            driver = webdriver.Edge(service=service, options=options)
            driver.get(f"https://www.youtube.com/results?search_query={song_name}")
            time.sleep(2)
            first_video = driver.find_element(By.ID, 'video-title')
            first_video.click()
        except Exception as e:
            speak("Sorry, I couldn't play the song.")
            print("❌ Error:", e)

def open_website_or_app(command):
    command = command.lower()

    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad.exe")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc.exe")

    else:
        speak("Sorry, I don't recognize that command.")

def get_time():
    now = datetime.datetime.now()
    speak(f"The current time is {now.strftime('%H:%M')}")

def get_date():
    today = datetime.date.today()
    speak(f"Today's date is {today.strftime('%B %d, %Y')}")

def tell_joke():
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "What do you call fake spaghetti? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "What do you get when you cross a snowman and a vampire? Frostbite!",
        "Why don't eggs tell jokes? They'd crack each other up!"
    ]
    joke = random.choice(jokes)
    speak(joke)

def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        speak(f"According to Wikipedia: {summary}")
    except:
        speak("Sorry, I couldn't find information on that.")

def get_system_info():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    speak(f"CPU usage is {cpu} percent. Memory usage is {memory} percent.")

def calculate(expression):
    try:
        result = eval(expression)
        speak(f"The result is {result}")
    except:
        speak("Sorry, I couldn't calculate that.")

def set_volume(level):
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = interface.QueryInterface(IAudioEndpointVolume)
        volume.SetMasterVolumeLevelScalar(level / 100, None)
        speak(f"Volume set to {level} percent")
    except:
        speak("Sorry, I couldn't adjust the volume.")

def listen_command():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("🎧 Listening...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        command = recognizer.recognize_google(audio).lower()
        print("🗣️ You said:", command)
        return command

if __name__ == "__main__":
    speak("Say 'Jarvis' to wake me up.")

    while True:
        try:
            wake = listen_command()
            if "jarvis" in wake:
                speak("Yes? What should I do?")

                command = listen_command()

                if "play" in command:
                    song = command.replace("play", "").strip()
                    play_song(song)

                elif "open" in command:
                    open_website_or_app(command)

                elif "time" in command:
                    get_time()

                elif "date" in command:
                    get_date()

                elif "joke" in command:
                    tell_joke()

                elif "wikipedia" in command or "search" in command:
                    query = command.replace("wikipedia", "").replace("search", "").strip()
                    search_wikipedia(query)

                elif "system info" in command:
                    get_system_info()

                elif "calculate" in command:
                    expr = command.replace("calculate", "").strip()
                    calculate(expr)

                elif "set volume to" in command:
                    try:
                        level = int(command.split("to")[-1].strip())
                        set_volume(level)
                    except:
                        speak("Please specify a volume level between 0 and 100.")

                elif "stop" in command or "exit" in command:
                    speak("Goodbye!")
                    break

                else:
                    speak("Sorry, I didn’t understand that.")
        except Exception as e:
            print("❌ Error:", e)
