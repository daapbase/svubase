import cv2
import numpy as np

def camera_change(prev_img_path: str, curr_img_path: str) -> float:
    a = cv2.imread(prev_img_path, cv2.IMREAD_GRAYSCALE)
    b = cv2.imread(curr_img_path, cv2.IMREAD_GRAYSCALE)
    if a is None or b is None:
        return 0.0

    diff = cv2.absdiff(a, b)
    score = np.mean(diff) / 255.0
    return round(float(score), 3)
