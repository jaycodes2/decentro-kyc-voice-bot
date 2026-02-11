import speech_recognition as sr
import pyttsx3
import json
import re
from datetime import datetime

# Initialize TTS engine and Speech Recognizer
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print(f"Bot: {text}")
    engine.say(text)
    engine.runAndWait()

def listen(prompt_text):
    speak(prompt_text)
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            print(f"User: {text}")
            return text.strip()
        except (sr.UnknownValueError, sr.WaitTimeoutError):
            return None
        except sr.RequestError:
            speak("Speech service is unavailable. Please try later.")
            return None

def validate_input(field_name, pattern=None, custom_validation=None):
    for attempt in range(3):
        user_input = listen(f"Please state your {field_name}.")
        if user_input:
            cleaned = user_input.replace(" ", "")

            if pattern and re.fullmatch(pattern, cleaned.upper()):
                return cleaned.upper()

            if custom_validation and custom_validation(user_input):
                return user_input.strip()

            if not pattern and not custom_validation and user_input.strip():
                return user_input.strip()

        if attempt < 2:
            speak(f"That {field_name} seems invalid. Please try again.")

    speak("Maximum attempts reached. Ending session for security.")
    return None

def validate_consent(text):
    text = text.lower()
    if "yes" in text:
        return True
    if "no" in text:
        return False
    return None

def start_kyc():
    speak("Welcome to Decentro KYC verification.")

    # 1. Name
    name = validate_input("full name")
    if not name:
        return

    # 2. Phone (10 digits)
    phone = validate_input(
        "10 digit phone number",
        custom_validation=lambda x: len(re.sub(r"\D", "", x)) == 10
    )
    if not phone:
        return
    phone = re.sub(r"\D", "", phone)

    # 3. PAN (10 alphanumeric, mock)
    pan = validate_input(
        "10 character P A N number",
        pattern=r"[A-Z]{5}[0-9]{4}[A-Z]"
    )
    if not pan:
        return

    # 4. Consent (with retries)
    consent = None
    for _ in range(3):
        response = listen("Do you consent to verification? Please say yes or no.")
        if response:
            consent = validate_consent(response)
            if consent is True:
                break
            if consent is False:
                speak("Consent denied. Ending session.")
                return
        speak("I could not understand your consent.")

    if consent is None:
        speak("Unable to capture consent. Ending session.")
        return

    # 5. Summary
    speak(f"Confirming. Name {name}. Phone {phone}. PAN {pan}.")

    kyc_data = {
        "name": name,
        "phone": phone,
        "pan": pan,
        "consent": True,
        "timestamp": datetime.utcnow().isoformat()
    }

    with open("kyc_session.json", "w") as f:
        json.dump(kyc_data, f, indent=4)

    speak("Thank you. Your details have been recorded successfully.")
    print(json.dumps(kyc_data, indent=4))

if __name__ == "__main__":
    start_kyc()
