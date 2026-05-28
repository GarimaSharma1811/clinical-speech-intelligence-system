import pyttsx3

engine = pyttsx3.init()

def speak_summary(summary):

    engine.say(summary)

    engine.runAndWait()