from pydantic import BaseModel, Field
from typing import Dict, List, Any


class SVU(BaseModel):
    """
    Semantic Video Unit (SVU)

    - signals: deterministic, low-level observations (audio, visual, motion)
    - annotations: semantic or model-derived information (transcripts, summaries)
    """
    svu_id: str
    video_id: str
    start_time: float
    end_time: float

    keyframes: List[str]

    signals: Dict[str, Any] = Field(default_factory=dict)
    annotations: Dict[str, Any] = Field(default_factory=dict)
