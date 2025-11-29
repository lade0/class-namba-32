import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os

# Speech-to-Text
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak now in English...")
        audio = recognizer.listen(source)

    try:
        print("🔍 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
    return ""

# Translate (sync)
def translate_text(text, target_language="hi"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"🌍 Translated text: {translation.text}")
    return translation.text

# Text-to-Speech
def speak(text, language="en"):
    tts = gTTS(text=text, lang=language)
    tts.save("output.mp3")
    os.system("start output.mp3")  # Windows

# Language selection
def display_language_options():
    print("🌍 Available translation languages:")
    print("1. Hindi (hi)")
    print("2. French (fr)")
    print("3. Arabic (ar)")
    print("4. Spanish (es)")
    print("5. Korean (ko)")
    print("6. Japanese (ja)")
    print("7. Portuguese (pt)")

    choice = input("Please select the target language number (1-7): ")

    language_dict = {
        "1": "hi",
        "2": "fr",
        "3": "ar",
        "4": "es",
        "5": "ko",
        "6": "ja",
        "7": "pt",
    }

    return language_dict.get(choice, "hi")

# Main program
def main():
    target_language = display_language_options()
    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(original_text, target_language)
        speak(translated_text, language=target_language)
        print("✅ Translation spoken out!")

if __name__ == "__main__":
    main()