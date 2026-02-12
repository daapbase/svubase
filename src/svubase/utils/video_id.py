from pathlib import Path

def derive_video_id(video_path: str) -> str:
    """
    Derive a stable video_id from input path.
    v0: filename stem (no extension).
    """
    return Path(video_path).stem
