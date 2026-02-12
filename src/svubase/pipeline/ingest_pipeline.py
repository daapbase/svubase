from pathlib import Path

from svubase.io.video_loader import load_video
from svubase.io.frame_extractor import extract_frames
from svubase.io.audio_extractor import extract_audio

from svubase.segmentation.boundary_detection import detect_boundaries
from svubase.segmentation.svu_builder import build_svus

from svubase.svu.serializer import write_svus
from svubase.svu.manifest import write_manifest
from svubase.utils.logging import get_logger
from svubase.utils.video_id import derive_video_id

logger = get_logger()

def ingest(video_path: str, out_dir: str):
    video_id = derive_video_id(video_path)
    out_dir = Path(out_dir) / video_id
    out_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info("Loading video metadata")
    cap, fps, _, duration = load_video(video_path)

    logger.info("Extracting frames")
    frames_dir = out_dir / "frames"
    frames = extract_frames(cap, fps, frames_dir)

    # ---- Detect visual boundaries
    logger.info("Detecting visual boundaries")
    boundaries = detect_boundaries(frames)
    if boundaries[-1] != frames[-1][0]:
        boundaries.append(frames[-1][0])

    video_id = Path(video_path).stem

    # ---- Extract audio
    logger.info("Extracting audio")
    audio_path = out_dir / "audio.wav"
    extract_audio(video_path, audio_path)

    # ---- Build SVUs (audio signals attached)
    logger.info("Building SVUs")
    svus = build_svus(
        video_id=video_id,
        boundaries=boundaries,
        frames=frames,
        audio_path=audio_path,
    )

    # ---- Persist outputs
    logger.info("Writing outputs ({} SVUs)".format(len(svus)))
    write_svus(svus, out_dir)

    write_manifest(
        out_dir=out_dir,
        video_id=video_id,
        source_path=str(video_path),
        duration_seconds=duration,
        fps=fps,
    )
    logger.info("Done")
