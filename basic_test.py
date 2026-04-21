import speech_recognition as sr
import pyttsx3
from google import genai
import webbrowser
import os
import time

# 1. Setup
client = genai.Client(api_key="AIzaSyAHgXfzvvz4ydzApISFtBNde4mIH3MOdJA")
engine = pyttsx3.init()
engine.setProperty('rate', 190)

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

# 2. Automation Logic
def perform_action(command):
    command = command.lower()
    
    if "open google" in command:
        speak("Opening Google, Sir.")
        webbrowser.open("https://www.google.com")
        return True
    
    elif "open youtube" in command:
        speak("Right away, Sir.")
        webbrowser.open("https://www.youtube.com")
        return True

    elif "open stack overflow" in command:
        speak("Opening Stack Overflow. Good luck with the code, Sir.")
        webbrowser.open("https://stackoverflow.com")
        return True
    
    elif "the time" in command:
        current_time = time.strftime("%I:%M %p")
        speak(f"The time is {current_time}, Sir.")
        return True

    return False # If no system command matches, let the AI handle it

# 3. Main Loop
r = sr.Recognizer()
with sr.Microphone() as source:
    speak("Automation protocols online. Ready, Sir.")
    r.adjust_for_ambient_noise(source, duration=1)
    
    while True:
        try:
            print("\nListening...")
            audio = r.listen(source, timeout=None, phrase_time_limit=5)
            user_text = r.recognize_google(audio)
            print(f"You: {user_text}")

            if any(word in user_text.lower() for word in ["exit", "stop", "bye"]):
                speak("Shutting down. Have a productive day, Sir.")
                break

            # Check for System Commands first
            if not perform_action(user_text):
                # If it's not a system command, ask the Brain
                response = client.models.generate_content(
                    model="gemini-2.5-flash", 
                    contents=f"Answer like Jarvis, very briefly: {user_text}"
                )
                speak(response.text)

        except sr.UnknownValueError:
            pass 
        except Exception as e:
            print(f"Status: {e}")