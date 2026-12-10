import sounddevice as sd
from scipy.io.wavfile import write
from pathlib import Path

SAMPLE_RATE = 16000
DURATION = 10
CHANNELS = 1
FILENAME = "sample.wav"

def record_audio(duration=10):
    print("Recording started...")
    audio_data = sd.rec(
        int(duration * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="int16"
    )
    sd.wait()
    folder = Path("audio")
    folder.mkdir(parents=True, exist_ok=True)
    file_path = folder/FILENAME
    write(file_path, SAMPLE_RATE, audio_data)
    print("Audio saved successfully")
    return file_path

if __name__ == "__main__":
    audio_path = record_audio(duration=10)
    print("Recording saved at : ", audio_path)