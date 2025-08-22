import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclib
import requests

recogniser = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    if "open" in c.lower():
        li = c.lower().replace(" ","")[4:]
        speak("ji maaleek")
        webbrowser.open(f"https://www.{li}.com")

    elif c.lower().startswith("play"):
        print(f"{c.lower()}")
        speak("ji maaleek")
        song = c.lower().split(" ")[1]
        link = musiclib.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        print(c.lower())
        speak("ji maaleek")
        r = requests.get("https://newsapi.org/v2/top-headlines?country=in&apiKey=f0bd8b0004c945e8a2c6b0b3c0cdd90e")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles:
                speak(article['title'])

    else:
        print(c.lower())
        speak("ji maaleek")


if __name__ == "__main__":
    print("Program started")
    speak("Initialising Joy")
    while True:
        r = sr.Recognizer()
        print("Listening....")

        try:
            with sr.Microphone() as source:
                print("Recognizing...")
                audio = r.listen(source, timeout=3, phrase_time_limit=2)
            start = r.recognize_google(audio) 
            print(start)

            if start.lower() == "joy":
                speak("Han ji")
                with sr.Microphone() as source:
                    print("Joy activated")
                    audio = r.listen(source, timeout=3, phrase_time_limit=2)
                    command = r.recognize_google(audio)
                    processcommand(command)

        except Exception as e:
            print("Error: {0}".format(e))
