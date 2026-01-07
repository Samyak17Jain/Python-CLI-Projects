
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your assistant. How can I help you today?")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio)
        print(f"You said: {query}")
    except:
        speak("Sorry, I didn’t catch that.")
        return ""
    return query.lower()

def run_jarvis():
    greet_user()
    while True:
        query = take_command()

        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {strTime}")

        elif 'open youtube' in query:
            speak("Opening YouTube...")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google...")
            webbrowser.open("https://www.google.com")

        elif 'wikipedia' in query:
            speak("Searching Wikipedia...")
            try:
                topic = query.replace("wikipedia", "")
                result = wikipedia.summary(topic, sentences=2)
                speak("According to Wikipedia...")
                speak(result)
            except:
                speak("Sorry, I couldn't find anything.")
        
        elif 'exit' in query or 'bye' in query:
            speak("Goodbye!")
            break

if __name__ == "__main__":
    run_jarvis()
