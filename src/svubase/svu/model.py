from dataclasses import dataclass, asdict, field
from typing import List, Dict, Any, Optional


@dataclass
class SVU:
    svu_id: str
    video_id: str

    start_time: float
    end_time: float
    duration_ms: int

    keyframes: List[str]

    signals: Dict[str, Any]
    quality: Dict[str, float]

    shot_id: Optional[str] = None
    annotations: Dict[str, Any] = field(default_factory=dict)

    extra: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self):
        return asdict(self)
