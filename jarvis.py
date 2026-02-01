import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from groq import Client
import os

recogniser = sr.Recognizer()
engine = pyttsx3.init()  ## Initialize the text-to-speech engine

music = {
    "dil bechara" : "https://youtu.be/PMCu0JtizCk?si=H_orjPLCfWe65SPj",
    "tare ginn" : "https://youtu.be/HhWum37Mg8o?si=Nb_WSY_-pPf_yIxg",
    "maskhari" : "https://youtu.be/8f6EPOKn6zg?si=6ZOOBVX3Vu1a16Pz",
    "kiston" : "https://youtu.be/hMyQI3unPL0?si=PKmNYeSLJXJIMtUR",
    "char kadam" : "https://youtu.be/WKbwopSXLWU?si=28nT74ssu95ox1OM",
    "jaan nisaar" : "https://youtu.be/WKbwopSXLWU?si=28nT74ssu95ox1OM",
    "aankhen khuli ho ya ho band" : "https://youtu.be/eM8Mjuq4MwQ?si=VGnhDovviJY2T1g9"
}


def speak(text):
    voices = engine.getProperty('voices')  # Get available voices
    engine.setProperty('voice', voices[0].id)  # choose a different voice  0-> boy   1 -> girl

    rate = engine.getProperty('rate')
    engine.setProperty('rate',120)
    engine.say(text)  # Make the engine say the text
    engine.runAndWait()  # Wait for the speech to finish

def ai(prompt):
    client = Client(api_key=os.getenv("GROQ_API_KEY"))
    chat_completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {"role": "system", "content": "You are Jarvis, a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    reply = chat_completion.choices[0].message.content
    print("Jarvis:", reply)
    speak(reply)

def processCommand(command):
    speak("Processing boss")
    print(f"Command: {command}")

    cmd = command.lower()    # Convert to lowercase once for easier matching

    if "youtube" in cmd:   # Common website commands
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "instagram" in cmd:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "twitter" in cmd or "x" in cmd:  # handles both
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")

    elif "linkedin" in cmd:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif "gmail" in cmd or "mail" in cmd:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")

    elif "facebook" in cmd:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "whatsapp" in cmd:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    elif "spotify" in cmd:
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")

    elif "amazon" in cmd:
        speak("Opening Amazon")
        webbrowser.open("https://www.amazon.in")

    elif "netflix" in cmd:
        speak("Opening Netflix")
        webbrowser.open("https://www.netflix.com")

    elif "chat gpt" in cmd or "openai" in cmd:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")
    
    elif cmd.lower().startswith("play"):  # for music
        song = cmd[5:].strip()  # get text after "play" and remove extra spaces
        if song in music:
            speak(f"Playing {song}")
            webbrowser.open(music[song])
        else:
            speak(f"Sorry boss, I couldn't find {song}")    

    elif "news" in cmd.lower():   # for news
        speak("Fetching top headlines for you boss...")
        try:
            apikey = os.getenv("NEWS_API_KEY")
            url = f"https://gnews.io/api/v4/top-headlines?country=in&lang=en&max=5&apikey={apikey}"
            r = requests.get(url)
            data = r.json()

            if "articles" in data and len(data["articles"]) > 0:
                for i, article in enumerate(data["articles"], start=1):
                    title = article.get("title", "No title")
                    print(f"{i}. {title}")
                    speak(f"News {i}: {title}")
            else:
                speak("Sorry boss, I couldn’t fetch the news.")
        except Exception as e:
            print("Error fetching news:", e)
            speak("There was an issue fetching the news boss.")

    else:
        cmd = cmd + " answer in less than 70 words"
        ai(cmd)


if __name__ == "__main__":
    speak("Hii boss")  # program open hote hi initializing jarvis bolega

    close = True
    while close:
        with sr.Microphone() as source:
            print("Listening...")  # try block me audio fun use krne se error ke chances kam ho jate hai
            try:
                recogniser.adjust_for_ambient_noise(source)  # Adjusts to background noise
                audio = recogniser.listen(source,timeout=10,phrase_time_limit=1)  # Capture audio input

                print("Recognizing...")
                word = recogniser.recognize_google(audio, language='en-in')  # Convert speech to text
                print(f"You said: {word}\n")

                if ("jarvis" in word.lower()):  #  jarvis word sunte hi activate ho jayega or aage ke command ke liye sunega
                    print("activated boss")
                    speak("activated boss")
                    while True:
                        with sr.Microphone() as source:
                            print("Listening for command...")
                            try:
                                audio = recogniser.listen(source)
                                command = recogniser.recognize_google(audio, language='en-in')
                                print(f"Command: {command}")

                                if command.lower() == "return":
                                    close = False
                                    break

                                processCommand(command)

                            except sr.WaitTimeoutError:
                                print("Timeout — no command detected boss.")
                                speak("No command detected boss.")
                            except sr.UnknownValueError:
                                print("Sorry boss, I didn't catch that.")
                                speak("Sorry boss, I didn't catch that.")
                            except sr.RequestError:
                                print("Network error boss.")
                                speak("Network error boss.")

            
            except sr.WaitTimeoutError:
                print("Listening timed out — no speech detected boss.")
                speak("Timeout, no speech detected boss.")
            except sr.UnknownValueError:
                print("Sorry boss, I didn't catch that.")
                speak("Sorry boss, I didn't catch that.")
            except sr.RequestError:
                print("Network error boss.")
                speak("Network error boss.")
    
    speak("bye boss")
    print("bye boss")