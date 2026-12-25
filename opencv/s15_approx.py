import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/cat_m.jpg", cv2.IMREAD_GRAYSCALE)

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다.")

_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# 오;곽선을 검출(.findContours)
