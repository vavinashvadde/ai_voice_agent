import speech_recognition as sr
import pyttsx3
from transformers import pipeline

# Load AI conversation model
chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Speak now...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text
    except:
        print("Sorry, I did not understand.")
        return ""

print("AI Agent: Hello! Let's practice English.")

speak("Hello! Let's practice English.")

while True:

    user_input = listen()

    if user_input == "":
        continue

    if "bye" in user_input.lower():
        speak("Good practice today. See you tomorrow.")
        break

    response = chatbot(user_input, max_length=50)[0]["generated_text"]

    print("AI:", response)
    speak(response)