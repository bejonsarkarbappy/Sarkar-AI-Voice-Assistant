import os
import re

import speech_recognition as sr
from gtts import gTTS
from playsound import playsound

recognizer = sr.Recognizer()


def is_bengali_text(text):
    return bool(re.search(r'[\u0980-\u09FF]', text))


# 🎙️ SPEAK FUNCTION (Female Voice)
def speak(text, lang='en'):
    print("Sarkar:", text)

    try:
        voice_lang = 'bn' if lang.startswith('bn') else 'en'
        tts = gTTS(text=text, lang=voice_lang, tld='co.in')
        tts.save("voice.mp3")
        playsound("voice.mp3")
        os.remove("voice.mp3")
    except Exception as e:
        print("Speech Error:", e)


def listen(language=None):
    try:
        with sr.Microphone() as source:
            print("Adjusting for noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)

            print("Listening...")
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)

        print("Processing...")

        lang_code = 'bn-BD' if language and language.startswith('bn') else 'en-IN'
        text = recognizer.recognize_google(audio, language=lang_code)
        print("You said:", text)

        return text.lower()

    except sr.WaitTimeoutError:
        print("No speech detected")
        return ""

    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""
