import cv2
import numpy as np
import matplotlib.pyplot as plt 

img = cv2.imread("./imge/cat.jpeg")

if img is None: 
    raise FileNotFoundError("이미지를 찾을 수 없습니다")

if img is None:
    raise FileNotFoundError("이미지를 찾을 수 없습니다")

# 픽셀 중앙값을 기반으로 입게값 계산 
med_val = np.median(img) # 201.0

lower = int(max(0, 0.7 * med_val))
upper = int(min(0, 1.3 * med_val))

# 가우시안 블러처리 
dst = cv2.GaussianBlur(img, (3, 3), 0)
# 임계값canny 엣지 검출 
dst = cv2.Canny(dst, lower, upper, 3)

cv2.imshow("img", img)
cv2.imshow("dst", dst)

cv2.waitKey(0)
cv2.destroyAllWindows()
