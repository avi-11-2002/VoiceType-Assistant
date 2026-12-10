import keyboard
import sounddevice as sd
from scipy.io.wavfile import write
from pathlib import Path
import numpy as np
import threading
import time

SAMPLE_RATE = 16000
CHANNELS = 1
HOTKEY = "right ctrl"

def record_while_pressed(stop_event=None):

    audio_frames = []

    recording_started = threading.Event()
    recording_finished = threading.Event()

    def audio_callback(indata, frames, time_info, status):

        if status:
            print("Audio status:", status)

        if recording_started.is_set():
            audio_frames.append(indata.copy())

    def start_recording():

        if not recording_started.is_set():
            audio_frames.clear()
            recording_started.set()
            print("Recording started...")

    def stop_recording():

        if recording_started.is_set():
            recording_finished.set()
            print("Recording stopped.")

    press_hook = keyboard.on_press_key(
        HOTKEY,
        lambda event: start_recording()
    )

    release_hook = keyboard.on_release_key(
        HOTKEY,
        lambda event: stop_recording()
    )

    print(f"Waiting for {HOTKEY.upper()}...")

    try:

        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="int16",
            callback=audio_callback
        ):

            while not recording_finished.is_set():

                if stop_event and stop_event.is_set():

                    if recording_started.is_set():
                        recording_finished.set()
                    else:
                        return None

                time.sleep(0.1)

    finally:
        keyboard.unhook_all()

    if not audio_frames:
        raise RuntimeError("No audio was recorded.")

    audio_data = np.concatenate(audio_frames, axis=0)

    output_dir = Path("audio")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "sample.wav"

    write(output_path, SAMPLE_RATE, audio_data)

    print("Audio saved successfully:", output_path)

    return output_path


if __name__ == "__main__":

    audio_path = record_while_pressed()

    if audio_path:
        print("Recording saved at:", audio_path)