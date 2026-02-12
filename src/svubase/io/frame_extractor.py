import cv2
from pathlib import Path


def extract_frames(cap, fps, out_dir: Path, sample_fps=1):
    out_dir.mkdir(parents=True, exist_ok=True)

    interval = int(round(fps / sample_fps))
    frames = []

    idx = 0
    frame_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if idx % interval == 0:
            t = idx / fps
            path = out_dir / f"frame_{frame_id:05d}.jpg"
            cv2.imwrite(str(path), frame)
            frames.append((t, path))
            frame_id += 1

        idx += 1

    return frames
