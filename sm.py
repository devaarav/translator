import SpeechRecognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language="en"):
  engine = pyttsx3.init()
  engine.setProperty("rate",150)
  voices = engine.getProperty("voices")


  if language == "en":
    engine.setProperty("voice",voices[0].id)
  else:
    engine.setProperty("voice",voices[1].id)

  engine.say(text)
  engine.runAndWait()

def speech_to_text(language="en"):
  recognizer = sr.Recognizer()
  with sr.Microphone() as source:
    print("Listening...")
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

    try:
      print("????,Recognizing...")
      text = recognizer.recognize_google(audio,language=language)
      print(f"You said: {text}")
      return text
    except sr.UnknownValueError:
      print("Sorry, I didn't understand that.")
      return ""
    except sr.RequestErroras as e:
      print("Sorry, I'm having trouble connecting to the speech recognition service.")
      return ""
def translate_text(text,target_language="en"):
  translator = Translator()
  translation = translator.translate(text,dest=target_language)
  print(f"Translation: {translation.text}")
  return translation.text

def display_language_options():
  print("Available Languages:")
  print("1. English")
  print("2. Hindi")
  print("3. Spanish")
  print("4. French")
  print("5. German")
  print("6. Italian")
  print("7. Japanese")
  print("8. Chinese")
  print("9. Russian")
  print("10. Arabic")
  print("11. Korean")
  print("12. Portuguese")
  print("13. Dutch")
  print("14. Swedish")
  print("15. Norwegian")
  print("16. Finnish")
  print("17. Turkish")
  print("18. Indonesian")
  print("19. Thai")
  print("20. Vietnamese")
  print("21. Hebrew")
  print("22. Catalan")

  choice = input("Enter the number of the language you want to translate to:(1-22) ")
  language_dict={
      "1":"en",
      "2":"hi",
      "3":"es",
      "4":"fr",
      "5":"de",
      "6":"it",
      "7":"ja",
      "8":"zh-cn",
      "9":"ru",
      "10":"ar",
      "11":"ko",
      "12":"pt",
      "13":"dt",
      "14":"sv",
      "15":"no",
      "16":"fi",
      "17":"tr",
      "18":"id",
      "19":"th",
      "20":"vi",
      "21":"he",
      "22":"ca"
  }

  return language_dict.get(choice,"es")

def main():
  target_language = display_language_options()
  original_text = speech_to_text()
  if not original_text:
    translated_text = translate_text(original_text,target_language)
  speak(translated_text,target_language="en")
  print("Translation Complete!")

if __name__ == "__main__":
  main()