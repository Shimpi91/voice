import speech_recognition as sr
import pyttsx3
import sounddevice as sd
import webbrowser
import numpy as np
from datetime import datetime


# =========================
# VOICE
# =========================

engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")

if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# =========================
# LISTEN
# =========================

recognizer = sr.Recognizer()


def listen():

    print("\nListening...")

    try:
        sample_rate = 16000
        duration = 5

        print("Speak now...")

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        audio_bytes = recording.tobytes()

        audio = sr.AudioData(
            audio_bytes,
            sample_rate,
            2
        )

        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand you.")
        return ""

    except sr.RequestError:
        speak("Please check your internet connection.")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""


# =========================
# START
# =========================

speak("Hello! I am your voice assistant.")

while True:

    command = listen()

    if "youtube" in command:
        speak("Okay! Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Okay! Opening Google.")
        webbrowser.open("https://www.google.com")

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "hello" in command or "hi" in command:
        speak("Hello! How are you?")

    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Okay! Goodbye!")
        break

    elif command:
        speak("I don't know that command yet.")