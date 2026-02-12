import cv2
import numpy as np


def frame_diff(img1, img2):
    g1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    return float(np.mean(cv2.absdiff(g1, g2)))
