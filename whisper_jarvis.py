"""
Minimal Modern Jarvis
No speech_recognition
No sounddevice
Uses OpenAI for voice input
"""

import openai
import pyttsx3
import datetime
import os
import requests
import platform
import sys

# =========================
# CONFIGURATION
# =========================

OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
WEATHER_API_KEY = None  # Optional

openai.api_key = OPENAI_API_KEY

# =========================
# TEXT TO SPEECH
# =========================

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# =========================
# VOICE INPUT (OpenAI Mic)
# =========================

def listen():
    """
    Uses OpenAI microphone transcription.
    Requires internet connection.
    """

    try:
        print("Listening... Speak now")

        audio = openai.audio.transcriptions.create(
            model="whisper-1",
            file=openai.audio.microphone()
        )

        text = audio.text.lower()
        print("You:", text)
        return text

    except Exception as e:
        print("Voice error:", e)
        return ""

# =========================
# WEATHER
# =========================

def get_weather(city="Chennai"):
    if not WEATHER_API_KEY:
        return "Weather API not configured."

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url).json()
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        return f"The temperature in {city} is {temp} degrees Celsius with {desc}."
    except:
        return "Unable to fetch weather."

# =========================
# AI RESPONSE
# =========================

def ask_ai(prompt):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
    except:
        return "AI service error."

# =========================
# SYSTEM INFO
# =========================

def system_info():
    return f"You are running {platform.system()} version {platform.release()}."

# =========================
# COMMAND HANDLER
# =========================

def handle_command(command):

    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today is {today}")

    elif "weather" in command:
        speak(get_weather("Chennai"))

    elif "open google" in command:
        os.system("open https://www.google.com")
        speak("Opening Google")

    elif "system info" in command:
        speak(system_info())

    elif "exit" in command or "stop" in command:
        speak("Goodbye Pavan!")
        sys.exit()

    else:
        response = ask_ai(command)
        speak(response)

# =========================
# MAIN LOOP
# =========================

def main():
    speak("Hello Pavan. I am your assistant. How can I help you?")

    while True:
        command = listen()
        if command:
            handle_command(command)

if __name__ == "__main__":
    main()
