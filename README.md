# VoiceType – AI-Powered Voice Dictation Assistant

VoiceType is a Windows-based Python voice dictation assistant that converts speech into clean, refined text and automatically inserts it into the currently active application.

It uses local speech recognition and LLM-based text refinement to provide a privacy-focused, offline-capable voice typing experience.

## Features

- **Push-to-talk recording:** Hold Right Ctrl to record speech and release it to stop.
- **Speech-to-text:** Uses Faster-Whisper for local speech recognition.
- **Audio processing:** Normalizes recorded audio using peak normalization.
- **Voice Activity Detection:** Implements RMS-based VAD to detect speech and extract audio segments.
- **AI text refinement:** Uses Llama 3.2 through Ollama to remove filler words and correct grammar while preserving the original meaning.
- **Automatic text insertion:** Uses clipboard and keyboard automation to paste refined text into the active application.
- **Offline processing:** Runs speech recognition and text refinement locally without requiring cloud APIs.

## How It Works

1. Hold Right Ctrl to start recording.
2. Release Right Ctrl to stop recording.
3. Normalize the recorded audio.
4. Apply RMS-based VAD to detect and extract speech segments.
5. Transcribe the segments using Faster-Whisper.
6. Combine the recognized text and refine it using Llama 3.2 through Ollama.
7. Automatically paste the refined text into the active application.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Speech Recognition | Faster-Whisper |
| Audio Processing | NumPy, SciPy |
| Audio Recording | SoundDevice |
| Voice Activity Detection | RMS-based VAD |
| Text Refinement | Ollama, Llama 3.2 |
| Keyboard Automation | keyboard |
| Clipboard Management | pyperclip |

## Project Structure

```text
VoiceType/
│
├── audio/
│   ├── audio_processor.py
│   ├── hotkey_recorder.py
│   ├── vad.py
│   └── __init__.py
│
├── automation/
│   ├── text_injector.py
│   └── __init__.py
│
├── transcription/
│   ├── text_refiner.py
│   ├── whisper_engine.py
│   └── __init__.py
│
├── outputs/
├── segments/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Windows 10 or Windows 11
- Python 3.11
- Ollama
- Llama 3.2 model
- Internet access for initial dependency and model downloads

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/avi-11-2002/VoiceType-Assistant.git
cd VoiceType-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv311
```

Activate it using Windows PowerShell:

```powershell
.\venv311\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama and download Llama 3.2:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running.

### 5. Run VoiceType

From the project root directory:

```bash
python main.py
```

## Usage

1. Run `python main.py` in the activated virtual environment.
2. Open the application where you want to insert text.
3. Hold Right Ctrl and speak.
4. Release Right Ctrl when finished.
5. Wait for transcription and AI refinement.
6. Your refined text will automatically be pasted at the cursor position.

## Offline Operation

VoiceType is designed to run locally using:

- Faster-Whisper for speech recognition.
- Ollama with Llama 3.2 for text refinement.
- Local audio processing and keyboard automation.

Internet access is required initially to install dependencies and download the required models.

Once all dependencies and models are downloaded, VoiceType can perform its complete dictation pipeline without an internet connection.

## Important Notes

- Ollama must be installed and running before launching VoiceType.
- The Llama 3.2 model must be downloaded locally.
- Faster-Whisper downloads its speech recognition model on first use if it is not already cached.
- VoiceType currently runs as a Python script rather than a standalone executable.
- Keyboard hooks and clipboard operations may be affected by Windows permissions or security software.

## Author

[**Avinash**](https://github.com/avi-11-2002)

Developed as a Python and AI-powered project.