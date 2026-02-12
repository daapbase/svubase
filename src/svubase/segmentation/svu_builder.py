from svubase.svu.model import SVU

from svubase.signals.audio.state import detect_speech_segments

from svubase.signals.visual.motion import compute_motion_score
from svubase.signals.visual.edges import compute_edge_density
from svubase.signals.visual.color_entropy import color_entropy
from svubase.signals.visual.camera_change import camera_change
from svubase.signals.visual.blur import blur_score
from svubase.io.artifact_refs import normalize_artifact_path
from svubase.utils.quality import visual_quality, audio_quality
from svubase.signals.visual.objects import detect_objects

def build_svus(video_id, boundaries, frames, audio_path):
    prev_signals = None
    shot_id = 0
    prev_raw_mid_frame_path = None

    svus = []

    for i in range(len(boundaries) - 1):
        start = boundaries[i]
        end = boundaries[i + 1]

        # --- representative frame for this SVU
        mid_frame = min(
            frames,
            key=lambda f: abs(f[0] - (start + end) / 2)
        )
        raw_mid_frame_path = str(mid_frame[1])          # real file path
        mid_frame_ref = normalize_artifact_path(raw_mid_frame_path)  # logical ref
     

        # --- visual: motion + structure
        motion_score = compute_motion_score(
            frames=frames,
            start_time=start,
            end_time=end,
        )

        visual_signal = {
            "motion_score": motion_score,
            "is_static": motion_score < 0.05,
            "edge_density": compute_edge_density(raw_mid_frame_path),
            "color_entropy": color_entropy(raw_mid_frame_path),
            "blur_score": blur_score(raw_mid_frame_path),
        }

        #visual
        if prev_raw_mid_frame_path is not None:
            cam_change = camera_change(
                prev_raw_mid_frame_path,
                raw_mid_frame_path,
            )
            visual_signal["camera_change"] = float(cam_change) if cam_change is not None else 0.0

            if cam_change is not None and cam_change > 0.3:   # tune later
                shot_id += 1

        # --- audio (SVU-local slice)
        audio_signal = detect_speech_segments(
            audio_path,
            start_time=start,
            end_time=end,
        )

        #delta
        delta = {}

        if prev_signals is not None:
            delta = {
                "motion_change": visual_signal["motion_score"] - prev_signals["visual"]["motion_score"],
                "audio_change": audio_signal.get("audio_ratio", 0.0)
                                - prev_signals["audio"].get("audio_ratio", 0.0),
            }

        #quality
        quality = {
            "visual": visual_quality(
                blur=visual_signal["blur_score"],
                edge_density=visual_signal["edge_density"],
                motion=visual_signal["motion_score"],
            ),
            "audio": audio_quality(
                audio_ratio=audio_signal.get("audio_ratio", 0.0),
                silence_ratio=audio_signal.get("silence_ratio", 1.0),
            ),
        }

        keyframe_path = str(mid_frame[1])

        objects = detect_objects(keyframe_path)

        annotations = {
            "objects": objects
        }


        start_ms = int(start * 1000)
        end_ms = int(end * 1000)
        duration_ms = end_ms - start_ms

        svus.append(
            SVU(
                svu_id=f"svu_{i:04d}",
                video_id=video_id,
                start_time=start,
                end_time=end,
                duration_ms=duration_ms,
                keyframes=[mid_frame_ref],
                signals={
                    "audio": audio_signal,
                    "visual": visual_signal,
                    "delta": delta,
                },
                quality=quality,
                annotations=annotations,
            )
        )

        prev_signals = {
            "audio": audio_signal,
            "visual": visual_signal,
        }
        prev_raw_mid_frame_path = raw_mid_frame_path
    return svus
