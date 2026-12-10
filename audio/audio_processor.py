from scipy.io.wavfile import read, write
import numpy as np
from pathlib import Path

def peak_normalization(audio_data):
    audio_float = audio_data.astype(np.float32) / 32768.0
    peak_amplitude = np.max(np.abs(audio_float))

    if peak_amplitude < 1e-3:
        return audio_float
    
    target_amplitude = 0.8
    scaling_factor = target_amplitude / peak_amplitude
    scaled = audio_float * scaling_factor
    return np.clip(scaled, -1.0, 1.0)

def process_audio(audio_file):
    sample_rate, audio_data = read(audio_file)
    normalized_audio = peak_normalization(audio_data)
    folder = Path("audio")
    folder.mkdir(parents=True, exist_ok=True)
    FILENAME = "normalized_sample.wav"
    write(folder / FILENAME, sample_rate, normalized_audio)
    print(f"Saved successfully to {folder/FILENAME}")
    return folder/FILENAME

if __name__ == "__main__":
    normalized_path = process_audio("audio/sample.wav")