import cv2
import numpy as np

def color_entropy(image_path: str) -> float:
    img = cv2.imread(image_path)
    if img is None:
        return 0.0

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hist = cv2.calcHist([hsv], [0,1], None, [30,32], [0,180,0,256])
    hist = hist / hist.sum()

    entropy = -np.sum(hist * np.log2(hist + 1e-9))
    return round(float(entropy), 3)
