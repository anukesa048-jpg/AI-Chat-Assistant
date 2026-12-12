import speech_recognition as sr
import pyttsx3
import win32com.client
import json
import pickle
import random
recognizer = sr.Recognizer()
engine = pyttsx3.init('sapi5')

def speak_text(text):
    print("Speaking:", text)
    voice = win32com.client.Dispatch("SAPI.SpVoice")
    voice.Speak(text)

def listen_voice():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text

    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        return ""

    except sr.RequestError:
        print("Speech recognition service is unavailable.")
        return ""
from preprocess import clean_text

with open("intents.json", "r") as file:
    intents = json.load(file)

with open("chatbot_model.pkl", "rb") as file:
    model, vectorizer, encoder = pickle.load(file)
conversation_history = []

def get_response(user_input):
    words = clean_text(user_input)
    processed_text = " ".join(words)

    if not processed_text.strip():
        return "Please enter a message."

    X = vectorizer.transform([processed_text])
    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]
    confidence = max(probabilities)

    if confidence < 0.10:
        return "Sorry, I don't understand. Could you rephrase?"

    tag = encoder.inverse_transform([prediction])[0]

    for intent in intents["intents"]:
        if intent["tag"] == tag:
            response = random.choice(intent["responses"])

            conversation_history.append({"user": user_input})
            conversation_history.append({"bot": response})

            return response

    return "Sorry, I couldn't find a response."

if __name__ == "__main__":
    print("AI Chat Assistant is ready!")
    while True:
        message = input("You: ")

        if message.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        print("Chatbot:", get_response(message))