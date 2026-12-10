# VoiceType – AI-Powered Voice Dictation Assistant

VoiceType is a Windows desktop voice dictation application that converts speech into clean, refined text and inserts it into the currently active application.

It combines local speech recognition with an LLM-based text refinement pipeline to make voice typing more natural and readable.

## Features

- **Push-to-talk recording:** Hold the Right Ctrl key to record your speech.
- **Speech-to-text:** Uses Faster-Whisper for local speech recognition.
- **Audio processing:** Normalizes recorded audio and uses RMS-based Voice Activity Detection (VAD) to identify speech segments.
- **AI text refinement:** Uses Llama 3.2 through Ollama to improve grammar and remove unnecessary filler words.
- **Multiple writing modes:** General, Email, and Chat.
- **Automatic text insertion:** Copies the refined text and pastes it into the active application.
- **Desktop GUI:** Built with PySide6.
- **Offline operation:** The application pipeline can run offline once the required models and dependencies are installed locally.

## How It Works

1. Hold Right Ctrl to start recording.
2. Release the key to finish recording.
3. The recorded audio is normalized.
4. RMS-based VAD detects and extracts speech segments.
5. Faster-Whisper converts the speech into text.
6. Llama 3.2 refines the recognized text according to the selected writing mode.
7. VoiceType inserts the final text into the active application.

## Technology Stack

- **Language:** Python
- **Desktop GUI:** PySide6
- **Speech Recognition:** Faster-Whisper
- **Audio Processing:** NumPy, SciPy, SoundDevice
- **Voice Activity Detection:** RMS-based VAD
- **Text Refinement:** Ollama, Llama 3.2
- **Keyboard Automation:** keyboard
- **Clipboard:** pyperclip
- **Packaging:** PyInstaller

## Project Structure

```text
VoiceType/
│
├── audio/
│   ├── __init__.py
│   ├── audio_processor.py
│   ├── hotkey_recorder.py
│   ├── record_audio.py
│   └── vad.py
│
├── automation/
│   ├── __init__.py
│   └── text_injector.py
│
├── GUI/
│   ├── __init__.py
│   ├── main_window.py
│   └── worker.py
│
├── transcription/
│   ├── __init__.py
│   ├── text_refiner.py
│   └── whisper_engine.py
│
├── outputs/
│   └── (not uploaded)
│
├── segments/
│   └── (not uploaded)
│
├── .gitignore
├── README.md
├── requirements.txt
├── main.py
└── VoiceType.spec
```

*The structure above describes the main project files. Keep any additional source files that are present in your actual project.*

## Requirements

- Windows 10 or Windows 11
- Python 3.11
- Ollama
- Llama 3.2 model
- Internet access for initial dependency and model downloads

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/VoiceType.git
cd VoiceType
```

### 2. Create a virtual environment

```bash
python -m venv venv311
```

Activate it in Windows PowerShell:

```powershell
.\venv311\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama and download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running before using VoiceType.

### 5. Launch VoiceType

From the project root:

```bash
python -m GUI.main_window
```

## Usage

1. Launch VoiceType.
2. Select a writing mode: General, Email, or Chat.
3. Click Start.
4. Open an application where you want to type.
5. Hold Right Ctrl and speak.
6. Release Right Ctrl.
7. Your refined text will be inserted into the active application.

## Build Windows Executable

Install PyInstaller:

```bash
pip install pyinstaller
```

Build the application:

```bash
pyinstaller --noconfirm --clean --windowed --onedir --name VoiceType --collect-all PySide6 --collect-all faster_whisper --collect-all ctranslate2 GUI/main_window.py
```

The generated application will be available in:

```text
dist/VoiceType/
```

Keep `VoiceType.exe` and the `_internal` folder together.

## Important Notes

- Ollama must be installed separately, with the `llama3.2` model downloaded.
- Faster-Whisper model files must be available locally. The model may need to be downloaded on first use.
- The executable does not include the Ollama service or its model.
- The application uses keyboard hooks and clipboard-based text insertion. Windows permissions or security software may affect these operations.
- Offline use requires all dependencies and model files to be available locally beforehand.

## Future Improvements

- More robust Voice Activity Detection.
- Customizable keyboard shortcuts.
- Additional writing and formatting modes.
- Improved error handling and application settings.
- A standalone installer for easier distribution.

## Author

[**Avinash**](https://github.com/avi-11-2002)

Developed as a Python and AI-powered desktop application project.