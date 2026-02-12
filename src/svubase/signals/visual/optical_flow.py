import cv2
import numpy as np

def optical_flow_magnitude(prev_img_path: str, curr_img_path: str) -> float:
    a = cv2.imread(prev_img_path, cv2.IMREAD_GRAYSCALE)
    b = cv2.imread(curr_img_path, cv2.IMREAD_GRAYSCALE)
    if a is None or b is None:
        return 0.0

    flow = cv2.calcOpticalFlowFarneback(
        a, b, None, 0.5, 3, 15, 3, 5, 1.2, 0
    )
    mag, _ = cv2.cartToPolar(flow[...,0], flow[...,1])
    return round(float(np.mean(mag)), 3)
