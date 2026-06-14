import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests 


recognizer = sr.Recognizer()
newsapi="d093053d72bc40248998159804e0e67d"

def speak(text):
    engine=pyttsx3.init()
    # print("Speaking:", text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    

def processcommand(c):
   if c.lower()=="open google" :
      webbrowser.open("https://google.com")

   elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")

   elif "open facebook" in c.lower():
      webbrowser.open("https://facebook.com") 

   elif "open linkedin" in c.lower():
      webbrowser.open("https://linkedin.com")

   elif "open whatsapp" in c.lower():
        webbrowser.open("https://web.whatsapp.com")     

   elif "open gmail" in c.lower():
        webbrowser.open("https://mail.google.com")

   elif "open chatgpt" in c.lower():
        webbrowser.open("https://chatgpt.com")

   elif "open github" in c.lower():
        webbrowser.open("https://github.com")

   elif "open stack overflow" in c.lower():
        webbrowser.open("https://stackoverflow.com")

   elif "open amazon" in c.lower():
        webbrowser.open("https://www.amazon.in")

   elif "open flipkart" in c.lower():
        webbrowser.open("https://www.flipkart.com")

   elif "open netflix" in c.lower():
        webbrowser.open("https://www.netflix.com")

   elif "open hotstar" in c.lower():
        webbrowser.open("https://www.hotstar.com")

   elif "open spotify" in c.lower():
        webbrowser.open("https://open.spotify.com")

   elif "open twitter" in c.lower() or "open x" in c.lower():
        webbrowser.open("https://x.com")

   elif "open reddit" in c.lower():
        webbrowser.open("https://www.reddit.com")

   elif "open wikipedia" in c.lower():
        webbrowser.open("https://www.wikipedia.org")

   elif "open canva" in c.lower():
        webbrowser.open("https://www.canva.com")

   elif "open drive" in c.lower():
        webbrowser.open("https://drive.google.com")

   elif "open maps" in c.lower():
        webbrowser.open("https://maps.google.com")

   elif "open prime video" in c.lower():
    webbrowser.open("https://www.primevideo.com")

   elif "open sony liv" in c.lower():
    webbrowser.open("https://www.sonyliv.com")

   elif "open zee5" in c.lower():
    webbrowser.open("https://www.zee5.com")

   elif "open jio cinema" in c.lower():
    webbrowser.open("https://www.jiocinema.com")
   elif "open pw"  in c.lower():
       webbrowser.open("https://www.pw.live.com") 

   elif "gemini"  in c.lower():
       webbrowser.open("https://gemini.google.com/")

   elif c.lower().startswith("play")     :
      #  song = c.lower().replace("play ", "")
       song=c.lower().split(" ")[1]
       link=musiclibrary.music[song]  
       webbrowser.open(link)

   elif "news" in c.lower() :
       r=requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")

       if r.status_code == 200:
        data = r.json()

        for article in data.get("articles", [])[:10]:
         speak(article["title"])
       else:
         print("Error:", r.status_code)
         speak("Unable to get news.")






 

if __name__=="__main__" :
    speak("Initializing jarvis.....")
    while True:
        #listen for the wake word "jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("Recognizing....")
        try:
          with sr.Microphone() as source:
            print("listening....")
            audio = r.listen(source,timeout=2,phrase_time_limit=2)
          word=r.recognize_google(audio)
          # print("Detected:", word)
          if(word.lower()=="jarvis"):
            print("Wake word detected")
            speak("how  can i help you")
         
            #listen for command
            with sr.Microphone() as source :
               print("jarvis active...")
               audio=r.listen(source)
               command=r.recognize_google(audio)

               processcommand(command)



          
    # recognize speech using Sphinx
        except Exception as e:
          print("Error; {0}".format(e))






