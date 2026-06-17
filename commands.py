import datetime
import webbrowser

from memory import remember
from voice import speak


def contains_any(text, words):
    return any(word in text for word in words)


def handle_command(text, lang='en'):
    text = text.lower()
    print("Command received:", text)
    response_lang = 'bn' if lang == 'bn' else 'en'

    # 🛑 STOP
    if contains_any(text, ["stop", "exit", "shutdown", "bondho", "bandho", "shesh", "thama", "বন্ধ", "শেষ", "থাম"]):
        if response_lang == 'bn':
            speak("শাটডাউন হচ্ছে। যখন চান তখন ডেকে নিন, বস।", lang='bn')
        else:
            speak("Shutting down. Call me anytime, boss.")
        exit()

    # 🔁 Language mode
    if contains_any(text, ["bangla mode", "bangla vasa", "bangla language", "make it bangla", "ami bangla", "ami bangla bolbo", "ami bangla te bolbo", "bangla te bolo", "বাংলা মোড", "বাংলা ভাষা", "বাংলায় বলো", "বাংলায় বল"]):
        remember("language", "bn")
        speak("বাংলা মোড সক্রিয় হয়েছে, বস।", lang='bn')
        return True

    if contains_any(text, ["english mode", "english language", "make it english", "ami english", "english e bolo", "ইংরেজি মোড", "ইংরেজি ভাষা", "ইংরেজিতে বলো", "ইংরেজিতে বল"]):
        remember("language", "en")
        speak("English mode is now active, boss.", lang='en')
        return True

    # 🎤 Name memory
    if any(phrase in text for phrase in ["my name is", "amar naam", "amar nam", "ami naam", "amar naam holo", "amar name"]):
        name = text
        for pattern in ["my name is", "amar naam holo", "amar naam", "amar nam", "ami naam", "ami nam", "amar name"]:
            if pattern in name:
                name = name.replace(pattern, "")
        name = name.strip()
        remember("name", name)

        if "bappy" in name.lower():
            remember("title", "boss")
            if response_lang == 'bn':
                speak("বুঝে নিয়েছি। আমি আপনাকে বস বলব।", lang='bn')
            else:
                speak("Understood. I will call you boss.")
        else:
            remember("title", name)
            if response_lang == 'bn':
                speak(f"আপনার সাথে পরিচয় হয়ে ভালো লাগলো {name}", lang='bn')
            else:
                speak(f"Nice to meet you {name}")
        return True

    # 🌐 YouTube
    if contains_any(text, ["youtube", "ইউটিউব", "ইউটিউব খুল", "ইউটিউব খোল"]):
        if response_lang == 'bn':
            speak("ইউটিউব খুলছি", lang='bn')
        else:
            speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
        return True

    # 🌐 Google
    if contains_any(text, ["google", "গুগল", "গুগল খুল", "গুগল খোল"]):
        if response_lang == 'bn':
            speak("গুগল খুলছি", lang='bn')
        else:
            speak("Opening Google")
        webbrowser.open("https://www.google.com")
        return True

    # 💬 WhatsApp
    if contains_any(text, ["whatsapp", "হোয়াটসঅ্যাপ", "হোয়াটসঅ্যাপ", "হোয়াটসঅ্যাপ খুল", "হোয়াটসঅ্যাপ খোল"]):
        if response_lang == 'bn':
            speak("হোয়াটসঅ্যাপ খুলছি", lang='bn')
        else:
            speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")
        return True

    # ⏰ Time
    if contains_any(text, ["time", "what time", "koto somoy", "koto ta somoy", "কত সময়", "কত সময়", "সময় কত", "সময় কত"]):
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        if response_lang == 'bn':
            speak(f"সময় {current_time}", lang='bn')
        else:
            speak(f"The time is {current_time}")
        return True

    # 🧠 Memory
    if contains_any(text, ["remember", "remember that", "mone rekho", "mone rakho", "মনে রেখ", "মনে রাখ", "মনে রেখো", "মনে রাখো"]):
        data = text.replace("remember that", "").replace("remember", "").replace("mone rekho", "").replace("mone rakho", "").replace("মনে রেখ", "").replace("মনে রাখ", "").replace("মনে রেখো", "").replace("মনে রাখো", "").strip()
        print("Saving memory:", data)
        remember("note", data)
        if response_lang == 'bn':
            speak("ঠিক আছে বস, আমি এটা মনে রাখবো।", lang='bn')
        else:
            speak("Got it boss, I will remember that.")
        return True

    # 🔍 Google Search
    if contains_any(text, ["search", "search for", "searching", "খুঁজ", "অনুসন্ধান", "searching for", "গুগলে খুঁজ", "গুগলে অনুসন্ধান"]):
        query = text
        for phrase in ["search for", "search", "searching for", "searching", "খুঁজ", "অনুসন্ধান", "গুগলে খুঁজ", "গুগলে অনুসন্ধান"]:
            query = query.replace(phrase, "")
        query = query.strip()
        if response_lang == 'bn':
            speak(f"{query} জন্য খুঁজছি", lang='bn')
        else:
            speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return True

    # 🎵 Play Song / Music
    if contains_any(text, ["play", "play song", "play music", "চলাও", "গান", "সুর", "সঙ্গীত চালাও", "মিউজিক চালাও"]):
        query = text
        for phrase in ["play song", "play music", "play", "চলাও", "গান", "সুর", "সঙ্গীত চালাও", "মিউজিক চালাও"]:
            query = query.replace(phrase, "")
        query = query.strip()

        if query == "":
            if response_lang == 'bn':
                speak("কি চালাতে হবে, বস?", lang='bn')
            else:
                speak("What should I play, boss?")
        else:
            if response_lang == 'bn':
                speak(f"{query} প্লে করছি ইউটিউবে", lang='bn')
            else:
                speak(f"Playing {query} on YouTube")
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        return True

    return False
