import os
import wave
from pathlib import Path
import numpy as np


def detect_speech_segments(
    wav_path: str | Path,
    start_time: float,
    end_time: float,
    energy_threshold=500,
):
    wav_path = str(wav_path)
    # ✅ Handle videos with no audio
    if not wav_path or not os.path.exists(wav_path):
        return {
            "has_audio": False,
            "audio_ratio": 0.0,
            "silence_ratio": 1.0,
        }
    wf = wave.open(wav_path, "rb")

    sample_rate = wf.getframerate()

    start_frame = int(start_time * sample_rate)
    end_frame = int(end_time * sample_rate)

    wf.setpos(start_frame)
    raw = wf.readframes(end_frame - start_frame)

    if not raw:
        return {
            "has_audio": False,
            "audio_ratio": 0.0,
            "silence_ratio": 1.0,
        }

    audio = np.frombuffer(raw, dtype=np.int16)

    frame_size = sample_rate // 10  # 100ms
    energies = []

    for i in range(0, len(audio), frame_size):
        chunk = audio[i:i + frame_size]
        if len(chunk) == 0:
            continue
        energies.append(np.mean(np.abs(chunk)))

    if not energies:
        return {
            "has_audio": False,
            "audio_ratio": 0.0,
            "silence_ratio": 1.0,
        }

    audio_frames = [e for e in energies if e > energy_threshold]
    audio_ratio = len(audio_frames) / len(energies)

    return {
        "has_audio": audio_ratio > 0.1,
        "audio_ratio": round(audio_ratio, 3),
        "silence_ratio": round(1 - audio_ratio, 3),
    }
