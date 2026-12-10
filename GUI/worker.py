from pathlib import Path
import threading
import time
from PySide6.QtCore import QThread, Signal
from audio.hotkey_recorder import record_while_pressed
from audio.audio_processor import process_audio
from audio.vad import segment_audio
from transcription.whisper_engine import transcribe_audio,save_transcripts
from transcription.text_refiner import refine_text
from automation.text_injector import inject_text

class VoiceTypeWorker(QThread):

    status_changed = Signal(str)
    transcription_finished = Signal(str)
    error_occurred = Signal(str)

    def __init__(self, mode="general"):
        super().__init__()

        self.mode = mode
        self.stop_event = threading.Event()

    def stop(self):
        self.stop_event.set()

    def run(self):
        while not self.stop_event.is_set():
            self.status_changed.emit("Ready. Hold Right Ctrl to speak.")

            try:
                audio_path = record_while_pressed(self.stop_event)

            except Exception as error:
                self.error_occurred.emit(f"Recording failed: {error}")
                break

            if audio_path is None or self.stop_event.is_set():
                break

            try:
                self.status_changed.emit("Processing audio...")

                normalized_path = process_audio(audio_path)

                segment_paths = segment_audio(normalized_path)

                if not segment_paths:
                    raise RuntimeError("No speech segments detected.")

                if self.stop_event.is_set():
                    break

                self.status_changed.emit("Transcribing speech...")

                transcripts = {}

                for seg in segment_paths:

                    filename = Path(seg).name
                    recognized_text = transcribe_audio(seg)

                    transcripts[filename] = recognized_text

                raw_transcription = " ".join(transcripts.values()).strip()

                if not raw_transcription:
                    raise RuntimeError("No speech recognized.")

                if self.stop_event.is_set():
                    break

                self.status_changed.emit("Refining text...")

                refined_transcription = refine_text(
                    raw_transcription,
                    mode=self.mode
                )

                if not refined_transcription or not refined_transcription.strip():
                    raise RuntimeError("Text refinement failed.")

                if self.stop_event.is_set():
                    break

                output_file = Path("outputs/transcripts.json")

                output_data = {
                    "mode": self.mode,
                    "segments": transcripts,
                    "raw_transcription": raw_transcription,
                    "refined_transcription": refined_transcription
                }

                save_transcripts(output_data, output_file)

                if self.stop_event.is_set():
                    break

                self.status_changed.emit("Inserting text...")

                inject_text(refined_transcription)

                self.transcription_finished.emit(refined_transcription)

            except Exception as error:

                self.error_occurred.emit(str(error))

                if self.stop_event.wait(0.5):
                    break

        self.status_changed.emit("VoiceType stopped.")
