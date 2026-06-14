import speech_recognition as sr
import pyttsx3
import sounddevice as sd
from scipy.io.wavfile import write
import webbrowser

# Initialize
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    fs = 44100
    duration = 3  # recording time in seconds

    print("Listening...")
    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype='int16'
    )
    sd.wait()

    write("voice.wav", fs, recording)

    with sr.AudioFile("voice.wav") as source:
        audio = recognizer.record(source)

    command = recognizer.recognize_google(audio)
    return command.lower()

if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            # Listen for wake word
            wake_word = listen()
            print("You said:", wake_word)

            if "jarvis" in wake_word:
                speak("Yes, how can I help you?")

                # Listen for actual command
                command = listen()
                print("Command:", command)

                if "youtube" in command:
                    speak("Opening YouTube")
                    webbrowser.open("https://www.youtube.com")

                elif "facebook" in command:
                    speak("Opening Facebook")
                    webbrowser.open("https://www.facebook.com")

                elif "instagram" in command:
                    speak("Opening Instagram")
                    webbrowser.open("https://www.instagram.com")

                elif "whatsapp" in command:
                    speak("Opening WhatsApp")
                    webbrowser.open("https://web.whatsapp.com")

                elif "google" in command:
                    speak("Opening Google")
                    webbrowser.open("https://www.google.com")

                elif "exit" in command or "stop" in command:
                    speak("Goodbye")
                    break

                else:
                    speak("Sorry, I don't understand that command.")

        except Exception as e:
            print("Error:", e)