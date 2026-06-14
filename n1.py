import pyttsx3


def speak(text):
    engine = pyttsx3.init()
   
    engine.say(text)
    engine.runAndWait()
    engine.stop()

speak("Initializing Jarvis")
speak("How can I help you")