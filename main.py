from pathlib import Path
from audio.hotkey_recorder import record_while_pressed
from audio.audio_processor import process_audio
from audio.vad import segment_audio
from transcription.whisper_engine import transcribe_audio, save_transcripts
from transcription.text_refiner import refine_text
from automation.text_injector import inject_text

MODE = "general"

def process_dictation():

    print("\nHold Right Ctrl to start speaking...")

    audio_path = record_while_pressed()
    normalized_path = process_audio(audio_path)
    segment_paths = segment_audio(normalized_path)

    if not segment_paths:
        print("No speech segments detected")
        return

    print("\nStarting transcription...")

    transcripts = {}
    for seg in segment_paths:
        filename = Path(seg).name
        recognized_text = transcribe_audio(seg)
        transcripts[filename] = recognized_text

    raw_combined_transcription = " ".join(transcripts.values())

    if not raw_combined_transcription.strip():
        print("No speech recognized")
        return

    print(f"\nRefining text using {MODE} mode...")

    refined_transcription = refine_text(raw_combined_transcription, mode=MODE)

    if not refined_transcription or not refined_transcription.strip():
        print("Text refinement failed.")
        return

    output_file = Path("outputs/transcripts.json")

    output_data = {
        "mode" : MODE,
        "segments" : transcripts,
        "raw_transcription" : raw_combined_transcription,
        "refined_transcription" : refined_transcription
    }

    save_transcripts(output_data, output_file)

    print("\nRefined Transcription:")
    print(refined_transcription)

    inject_text(refined_transcription)

    print("\nVoiceType completed successfully!")

def main():

    print(f"Selected mode: {MODE}")
    print("VoiceType is running continuously.")
    print("Hold Right Ctrl to dictate.")
    print("Press Ctrl+C in this terminal to exit.")

    try:
        while True:
            process_dictation()

    except KeyboardInterrupt:
        print("\n\nVoiceType stopped. Goodbye!")


if __name__ == "__main__":
    main()