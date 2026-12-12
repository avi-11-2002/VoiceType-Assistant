from pathlib import Path
from faster_whisper import WhisperModel
import json

model = WhisperModel(
    "large-v2",
    device="cpu",
    compute_type="int8"
)

def transcribe_audio(audio_file):
    audio_path = Path(audio_file)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    segments, info = model.transcribe(
        str(audio_path),
        language="en",
        beam_size=5
    )
    transcript = " ".join(
        segment.text.strip() for segment in segments
    )
    return transcript.strip()

def transcribe_all_segments(segments_folder):
    folder = Path(segments_folder)
    transcripts = {}
    for wav_file in sorted(folder.glob("*.wav")):
        transcripts[wav_file.name] = transcribe_audio(wav_file)
    return transcripts

def save_transcripts(output_data, output_file):
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=4, ensure_ascii=False)

if __name__ == "__main__":
    result = transcribe_audio("segments/speech_clip_1.wav")
    print("Transcription:", result)