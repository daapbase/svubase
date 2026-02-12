from pathlib import Path
from datetime import datetime, timezone
import json


def write_manifest(
    out_dir: Path,
    video_id: str,
    source_path: str,
    duration_seconds: float,
    fps: float,
    svu_schema_version: str = "0.1",
    bundle_version: str = "0.1",
    producer_name: str = "svubase",
    producer_version: str = "0.1.0",
):
    manifest = {
        "bundle_version": bundle_version,
        "svu_schema_version": svu_schema_version,
        "video": {
            "video_id": video_id,
            "source_path": source_path,
            "duration_seconds": duration_seconds,
            "fps": fps,
        },
        "artifacts": {
            "svus": "svus.json",
            "frames_dir": "frames/",
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "producer": {
            "name": producer_name,
            "version": producer_version,
        },
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)
