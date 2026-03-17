import speech_recognition as sr
import os
import webbrowser
import openai
from config import apikey
import datetime
import random
import numpy as np


def say(text):
    os.system(f"say {text}")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source :
        r.pause_threshold = 0.6
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"user said: {query}")
            return query
        except Exception as e:
            return "sorry .can you say it again"

if __name__ == '__main__':
    print( 'Your virtual voice assistant')
    say ("Hello im Jake ")
    while True:
        print("Listening...")
        query = takecommand()
        sites = [["youtube", "https://www.youtube.com"], ["wikipedia",
                "https://www.wikipedia.com"],["google", "https://www.google.com"],["openai", "https://www.chat."
                "openai.com"],["kdk", "www.kdkce.edu.in"],["instagram", "https://www.instagram.com"]]
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                say(f"opening {site[0]} sir...")
                webbrowser.open(site[1])
        if "open music" in query:
            musicpath = ("/Users/kartikkaramore/downloads/chicha.mp3")
            os.system(f"open {musicpath}")

        if "play music" in query:
            musicpath = ("/Users/kartikkaramore/downloads/chicha.mp3")
            os.system(f"open {musicpath}")

        if "the time" in query:
            strfTime = datetime.datetime.now().strftime("%H:%M:%S")
            say(f"The time is {strfTime}")

        if "the date" in query:
            strfTime = datetime.datetime.now().strftime("%d:%B:%Y")
            say(f"The date is {strfTime}")

        if "open facetime".lower() in query.lower():
            os.system(f"open /System/Applications/FaceTime.app")

        if "open Movie".lower() in query.lower():
            os.system(f"open /Applications/iMovie.app")

        elif 'search on youtube' in query:
            query = query.replace("search on youtube", "")
            webbrowser.open(f"www.youtube.com/results?search_query={query}")





        if "hello" in query:
            responsepath = ("/Users/kartikkaramore/downloads/arnold_hi.mp3")
            os.system(f"open {responsepath}")
            if "jake" in query:
                actas = ("/Users/kartikkaramore/Downloads/arnold_hi.mp3")
                os.system(f"open{actas}")



        #say(query)
