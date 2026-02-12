import cv2
from pathlib import Path
from typing import List
from svubase.signals.visual.diff import frame_diff


def detect_boundaries(frames: List[tuple], threshold=20.0):
    boundaries = [frames[0][0]]

    for i in range(1, len(frames)):
        img1 = cv2.imread(str(frames[i - 1][1]))
        img2 = cv2.imread(str(frames[i][1]))

        diff = frame_diff(img1, img2)
        if diff > threshold:
            boundaries.append(frames[i][0])

    return boundaries
