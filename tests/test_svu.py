import json

#Change <video_id> to the actual video ID you want to test
with open("out/<video_id>/svus.json") as f:
    svus = json.load(f)

assert len(svus) > 0

required_fields = [
    "svu_id", "start_time", "end_time", "duration_ms",
    "keyframes", "signals", "quality", "annotations", "shot_id", "extra"
]

for svu in svus:
    for field in required_fields:
        assert field in svu, f"Missing {field}"

    assert svu["duration_ms"] > 0
    assert isinstance(svu["signals"]["visual"]["motion_score"], float)

print("SVU validation passed ✔")
