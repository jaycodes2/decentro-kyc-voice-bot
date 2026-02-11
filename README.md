
---

# Decentro KYC Voice AI Prototype

This repository contains a Python-based command-line voice bot designed to simulate a compliant KYC (Know Your Customer) onboarding process for Decentro. The bot uses Speech-to-Text (STT) and Text-to-Speech (TTS) to interact with users, validate their data, and capture verbal consent.

## 🚀 Features

* **Interactive Voice Flow**: Automated greeting and data collection (Name, Phone, PAN, Consent).
* **Intelligent Validation**:
* Validates 10-digit phone numbers.
* Validates 10-character alphanumeric PAN strings using Regex.


* **Robust Error Handling**: Implements a retry mechanism that allows for 2 reprompts (3 attempts total) per field if input is not understood or invalid.
* **Verbal Consent Capture**: Explicitly checks for "yes/no" responses to satisfy compliance requirements.
* **Structured Output**: Automatically generates a `kyc_session.json` file for backend integration.

---

## 🛠️ Prerequisites

Before running the script, ensure you have Python 3.x installed. You will also need to install system-level audio drivers:

* **Windows**: No additional drivers usually required.
* **macOS**: `brew install portaudio`
* **Linux**: `sudo apt-get install python3-pyaudio`

---

## 📥 Installation

1. **Clone the repository**:
```bash
git clone https://github.com/your-username/decentro-kyc-voice-bot.git
cd decentro-kyc-voice-bot

```


2. **Install dependencies**:
```bash
pip install -r requirements.txt

```


*(The requirements include `SpeechRecognition`, `pyttsx3`, and `PyAudio`.)*

---

## 📋 Usage

1. **Run the bot**:
```bash
python main.py

```


2. **Follow the prompts**:
* Speak clearly when prompted for your name, phone number, and PAN.
* Say "Yes" or "No" when asked for consent.


3. **Check the Output**:
* The final data will be printed in the terminal and saved to `kyc_session.json`.



---

## ⚙️ Technical Details

* **Speech-to-Text (STT)**: Uses the `recognize_google` engine to ensure reliable speech recognition during the demo, especially for proper nouns and alphanumeric inputs. The application logic is designed to be ASR-agnostic, and in a production or compliance-sensitive environment, this component would be replaced with an approved on-device or secure ASR service without impacting the KYC flow.
* **Text-to-Speech (TTS)**: Uses `pyttsx3`, a cross-platform offline library that integrates with your operating system's native voice engine.
* **Data Format**: The session is logged with a UTC timestamp for audit purposes.
* **Compliance Note**: PAN validation is intentionally simplified to a length and character check since this is a mock KYC flow. Real-world PAN validation would enforce the official structural format and additional backend verification.


### Sample JSON Output

```json
{
    "name": "ARJUN SHARMA",
    "phone": "9876543210",
    "pan": "ABCDE1234F",
    "consent": true,
    "timestamp": "2023-10-27T12:45:30.000Z"
}

```



## 🎥 Submission Requirements Checklist

* **Python Script**: Core logic with validation and retry loops.
* **Requirements.txt**: Listing all necessary libraries.
* **Sample JSON**: Included in the repo after a successful test run.
* **1-Minute Demo**

## 📹 Screen recording (via phone) demonstrating a complete KYC voice flow
* [Demo Video Link](https://drive.google.com/file/d/15iUVTiUFiONueVhzLkUSpGQrdrQNBAIc/view?usp=drivesdk)






