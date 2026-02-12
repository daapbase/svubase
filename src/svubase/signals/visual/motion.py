import cv2
import numpy as np

def motion_direction_entropy(flow):
    mag, ang = cv2.cartToPolar(flow[...,0], flow[...,1])
    hist, _ = np.histogram(ang, bins=8, range=(0, 2*np.pi), density=True)
    return float(-np.sum(hist * np.log(hist + 1e-6)))

def compute_motion_score(frames, start_time, end_time):
    """
    frames: List[(timestamp, frame_path)]
    Returns normalized motion score between 0 and 1
    """

    svu_frames = [
        f for t, f in frames if start_time <= t <= end_time
    ]

    if len(svu_frames) < 2:
        return 0.0

    diffs = []

    prev = cv2.imread(str(svu_frames[0]), cv2.IMREAD_GRAYSCALE)

    for frame_path in svu_frames[1:]:
        curr = cv2.imread(str(frame_path), cv2.IMREAD_GRAYSCALE)
        if curr is None or prev is None:
            continue

        diff = cv2.absdiff(curr, prev)
        diffs.append(np.mean(diff) / 255.0)
        prev = curr

    if not diffs:
        return 0.0

    return round(float(np.mean(diffs)), 3)
