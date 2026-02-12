import subprocess
from pathlib import Path
import shutil

if shutil.which("ffmpeg") is None:
    raise RuntimeError(
        "ffmpeg not found. Please install ffmpeg and add it to PATH."
    )

def extract_audio(video_path: str, out_wav: Path):
    out_wav.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-ac", "1",
        "-ar", "16000",
        str(out_wav)
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
