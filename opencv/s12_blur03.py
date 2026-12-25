import cv2
import numpy as np
import matplotlib.pyplot as plt 

img = cv2.imread("./image/face.jpg")

if img is None: 
    raise FileNotFoundError("이미지를 찾을 수 없습니다")
# 블러를 처리할 영역
srcQruad = np.array([[140, 320], [140, 680], [500, 680], [500, 320]], np.int32)
# 전체 이미지에 가우시안 블러
blurred = cv2.GaussianBlur(img, (99, 99), 30)
# 마스크를 넣고 싶은 영역만 흰샌으로 칠하는 마스크를 생성 
mask = np.zeros(img.shape[:2], dtype=np.uint8)
cv2.fillPoly(mask, [srcQruad], 255)

result = np.where(mask[:, :, None] == 255, blurred, img)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result_rgb)
plt.title("Blurred Image")
plt.axis("off")

plt.show()