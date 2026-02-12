import cv2
import numpy as np


def compute_edge_density(frame_path):
    img = cv2.imread(str(frame_path), cv2.IMREAD_GRAYSCALE)
    if img is None:
        return 0.0

    edges = cv2.Canny(img, threshold1=100, threshold2=200)
    edge_pixels = np.sum(edges > 0)
    total_pixels = edges.size

    return round(edge_pixels / total_pixels, 3)
