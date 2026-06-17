import datetime
import re
import time

from brain import ask_ai
from commands import handle_command
from memory import recall
from voice import listen, speak


def is_bangla_text(text):
    return bool(re.search(r'[\u0980-\u09FF]', text))


def determine_language(text):
    text = text.lower()
    if "bangla" in text or "বাংলা" in text:
        return "bn"
    if "english" in text or "ইংরেজি" in text:
        return "en"
    if is_bangla_text(text):
        return "bn"
    return recall("language") or "en"


def greet(title, language):
    hour = datetime.datetime.now().hour

    if language == "bn":
        if hour < 12:
            greet_text = "শুভ সকাল"
        elif hour < 18:
            greet_text = "শুভ অপরাহ্ন"
        else:
            greet_text = "শুভ সন্ধ্যা"

        speak(f"{greet_text}, {title}।", lang="bn")
        speak("সারকার প্রস্তুত। আপনি কি চান?", lang="bn")
        return

    if hour < 12:
        greet_text = "Good morning"
    elif hour < 18:
        greet_text = "Good afternoon"
    else:
        greet_text = "Good evening"

    speak(f"{greet_text}, {title}.")
    speak("Sarkar is ready. What do you need?")


def main():
    print("Sarkar starting...")

    title = recall("title") or "boss"
    default_language = recall("language") or "en"

    if default_language == "bn":
        speak("সারকার সিস্টেম আরম্ভ হয়েছে।", lang="bn")
    else:
        speak("Sarkar system initialized.")

    session_language = default_language

    while True:
        try:
            text = listen(language='bn-BD' if session_language == 'bn' else None)
            print("You said:", text)

            if not text or text.strip() == "":
                continue

            text_language = determine_language(text)
            if handle_command(text, text_language):
                session_language = text_language
                continue

            if "sarkar" in text or "সারকার" in text:
                session_language = determine_language(text)
                greet(title, session_language)

                query = text.replace("sarkar", "").replace("সারকার", "").strip()
                print("Query:", query)

                if query:
                    result = handle_command(query, session_language)
                    if result:
                        time.sleep(1)
                    else:
                        try:
                            response = ask_ai(query, title, session_language)
                            speak(response, lang=session_language)
                        except Exception as e:
                            print("AI error:", e)
                            if session_language == "bn":
                                speak("এখন AI ব্যবহার করা যাচ্ছে না, বস।", lang="bn")
                            else:
                                speak("I cannot access AI right now, boss.")

                while True:
                    query = listen(language='bn-BD' if session_language == 'bn' else None)
                    print("Query:", query)

                    if not query or query.strip() == "":
                        continue

                    new_language = determine_language(query)
                    if new_language != session_language:
                        session_language = new_language

                    result = handle_command(query, session_language)
                    if result:
                        time.sleep(1)
                        continue

                    try:
                        response = ask_ai(query, title, session_language)
                        speak(response, lang=session_language)
                    except Exception as e:
                        print("AI error:", e)
                        if session_language == "bn":
                            speak("এখন AI ব্যবহার করা যাচ্ছে না, বস।", lang="bn")
                        else:
                            speak("I cannot access AI right now, boss.")
        except KeyboardInterrupt:
            print("\nSarkar stopped by user")
            break
        except Exception as e:
            print("ERROR:", e)
            speak("Something went wrong, boss.")


if __name__ == "__main__":
    main()
