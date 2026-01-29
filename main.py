import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import datetime
from google import genai
from config import GEMINI_API_KEY  # Your Gemini API key

# ---------------- INITIALIZE GEMINI ----------------
client = genai.Client(api_key=GEMINI_API_KEY)
chat_session = client.chats.create(model="gemini-2.5-flash")

# ---------------- INITIALIZE TEXT-TO-SPEECH ----------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)  # Speech speed
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Choose first available voice

def say(text):
    """Speak the text"""
    engine.say(text)
    engine.runAndWait()

# ---------------- CHAT MEMORY ----------------
chatStr = ""

# ---------------- CHAT FUNCTION ----------------
def chat(query):
    """Send query to Gemini and get response"""
    global chatStr
    chatStr += f"User: {query}\nAssistant: "

    try:
        response = chat_session.send_message(chatStr)
        reply = response.text.strip()

        if reply:
            print("Selena:", reply)
            say(reply)  # Speak AI chat response
            chatStr += reply + "\n"
            return reply
        else:
            print("Selena: I didn't get a response.")
            say("I didn't get a response.")
            return ""

    except Exception as e:
        print("Gemini API Error:", e)
        say("Sorry, I cannot respond right now.")
        return ""

# ---------------- AI PROMPT TO FILE ----------------
def ai(prompt):
    """Write AI response to a text file"""
    try:
        response = chat_session.send_message(prompt)
        text = response.text.strip()

        if not os.path.exists("AI"):
            os.mkdir("AI")

        with open("AI/response.txt", "w", encoding="utf-8") as f:
            f.write(text)

        print("Selena: I have written the response to a file.")
        say("I have written the response to a file.")

    except Exception as e:
        print("Gemini API Error:", e)
        say("I cannot write the response right now.")

# ---------------- SPEECH INPUT ----------------
def takeCommand():
    """Take microphone input and convert to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
        return query.lower()
    except:
        return ""

# ---------------- MAIN LOOP ----------------
if __name__ == "__main__":
    print("Welcome to Selena A.I")
    say("Welcome to Selena A I")

    while True:
        query = takeCommand()
        if not query:
            continue

        # ---------------- OPEN WEBSITES ----------------
        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "wikipedia": "https://www.wikipedia.com"
        }

        opened_site = False
        for site in sites:
            if f"open {site}" in query:
                print(f"Opening {site}")
                say(f"Opening {site}")
                webbrowser.open(sites[site])
                opened_site = True
                break
        if opened_site:
            continue

        # ---------------- PLAY MUSIC ----------------
        if "open music" in query:
            music_path = r"C:\Users\aryak\Downloads\doroon.mp3"
            if os.path.exists(music_path):
                os.startfile(music_path)
                say("Playing music.")
            else:
                print("Music file not found.")
                say("Music file not found.")
            continue

        # ---------------- TIME ----------------
        elif "time" in query:
            now = datetime.datetime.now()
            print(f"The time is {now.hour}:{now.minute}")
            say(f"The time is {now.hour} hours and {now.minute} minutes")
            continue

        # ---------------- WINDOWS APPS ----------------
        elif "open notepad" in query:
            os.system("notepad")
            say("Opening Notepad.")
            continue

        elif "open calculator" in query:
            os.system("calc")
            say("Opening Calculator.")
            continue

        # ---------------- AI FILE RESPONSE ----------------
        elif "using artificial intelligence" in query:
            ai(query)
            continue

        # ---------------- RESET CHAT ----------------
        elif "reset chat" in query:
            chatStr = ""
            print("Chat memory cleared.")
            say("Chat memory cleared.")
            continue

        # ---------------- EXIT ----------------
        elif "selena quit" in query or "exit" in query:
            print("Goodbye Arya")
            say("Goodbye Arya")
            break

        # ---------------- CHAT ----------------
        else:
            chat(query)
