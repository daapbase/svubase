import cv2
import numpy as np

def blur_score(image_path: str) -> float:
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return 0.0

    lap = cv2.Laplacian(img, cv2.CV_64F)
    return round(float(lap.var()), 3)
