import json
from pathlib import Path
from typing import List
from .model import SVU


def write_svus(svus: List[SVU], out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    data = [svu.to_dict() for svu in svus]

    with open(out_dir / "svus.json", "w") as f:
        json.dump(data, f, indent=2)
