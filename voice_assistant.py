import speech_recognition as sr
import pyttsx3
import os
import pyautogui
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language='en-in')
        print(f"🗣️ You said: {command}")
    except:
        print("❌ Sorry, I didn't catch that.")
        return ""
    return command.lower()

speak("Hello Ares! I am your assistant. How can I help you today?")

while True:
    query = take_command()

    if 'open chrome' in query:
        speak("Opening Google Chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    elif 'open notepad' in query:
        speak("Opening Notepad")
        os.startfile("notepad.exe")

    elif 'screenshot' in query:
        speak("Taking screenshot")
        pyautogui.screenshot("screenshot.png")

    elif 'search' in query:
        speak("What should I search for?")
        search_query = take_command()
        if search_query:
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
            speak(f"Searching for {search_query}")

    elif 'exit' in query or 'quit' in query or 'stop' in query:
        speak("Goodbye Ares! Have a great day.")
        break

    elif query != "":
        speak("You said " + query)
