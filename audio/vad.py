from scipy.io.wavfile import read, write
import numpy as np
from pathlib import Path

def segment_audio(audio_file, pad_ms=200):
    sample_rate, audio_data = read(audio_file)
    audio_data = audio_data.flatten()

    frame_duration = 30

    samples_per_frame = int(sample_rate * (frame_duration / 1000))
    pad_samples = int(sample_rate * (pad_ms / 1000))

    remainder = len(audio_data) % samples_per_frame

    if remainder != 0:
        pad_length = samples_per_frame - remainder
        padded_audio = np.pad(audio_data, (0, pad_length), mode="constant")
    else:
        pad_length = 0
        padded_audio = audio_data

    frames = padded_audio.reshape(-1, samples_per_frame)

    final_rms = []
    def calculate_rms(frame):
        rms = np.sqrt(np.mean(np.square(frame)))
        return rms

    for frame in frames:
        final_rms.append(calculate_rms(frame))

    mean_rms = sum(final_rms) / len(final_rms)
    minimum_threshold = 0.015
    threshold = max(0.3 * mean_rms, minimum_threshold)

    classifications = []
    for rms in final_rms:
        if rms > threshold:
            classifications.append("speech")
        else:
            classifications.append("silence")

    min_silence_frames = 10
    min_speech_frames = 20

    segments = []
    start_idx = None
    speech_count = 0
    silence_count = 0 

    for idx, label in enumerate(classifications):
        if label == "speech":
            if start_idx is None:
                start_idx = idx
            speech_count += 1
            silence_count = 0
        else:
            if start_idx is not None:
                silence_count += 1
                if silence_count >= min_silence_frames:
                    end_idx = idx - silence_count + 1
                    if speech_count >= min_speech_frames: 
                        segments.append((start_idx, end_idx))
                    start_idx = None
                    speech_count = 0
                    silence_count = 0

    if start_idx is not None:
        end_idx = (
            len(classifications) - silence_count
            if silence_count > 0
            else len(classifications)
        )
        if speech_count >= min_speech_frames:
            segments.append((start_idx, end_idx))


    max_gap_ms = 300
    max_gap_frames = int(max_gap_ms / frame_duration)

    merged_segments = []

    for start, end in segments:
        if not merged_segments:
            merged_segments.append([start, end])
        else:
            previous_end = merged_segments[-1][1]
            gap = start - previous_end

            if gap <= max_gap_frames:
                merged_segments[-1][1] = end
            else:
                merged_segments.append([start, end])

    segments = merged_segments

    extracted_segments = []
    for segment in segments:
        start_frame = segment[0]
        end_frame = segment[1]

        raw_start_sample = start_frame * samples_per_frame
        raw_end_sample = end_frame * samples_per_frame

        start_sample = max(0, raw_start_sample - pad_samples)
        end_sample = min(len(audio_data), raw_end_sample + pad_samples)

        segment_audio_slice = audio_data[start_sample:end_sample]
        extracted_segments.append(segment_audio_slice)
    
    output_dir = Path("segments")
    output_dir.mkdir(parents=True, exist_ok=True)
    for old_file in output_dir.glob("*.wav"):
        old_file.unlink()

    segment_path = []
    for idx, speech_clip in enumerate(extracted_segments, start = 1):
        output_path = output_dir / f"speech_clip_{idx}.wav"
        write(output_path, sample_rate, speech_clip)
        segment_path.append(output_path)
    return segment_path

if __name__ == "__main__":
    segment_paths = segment_audio("audio/normalized_sample.wav")
    print("Files saved at:", segment_paths)