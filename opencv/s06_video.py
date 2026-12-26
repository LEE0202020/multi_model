import cv2
import sys
import os

# video 무료 소스 
# - https://pixabay.com/ko/videos/
# - https://www.pexels.com/

# vieoCature
cap = cv2.VideoCapture("./videos/cat.mp4")

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다")
    sys.exit()

# 동영상 정보 출력 
print("동영상 불러오기 완료했습니다")
print(f"동영상 기로 사이즈 :{int(cap.get (cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"동영상 세로 사이즈 :{int(cap.get (cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"동영상 프레임 수 :{int(cap.get (cv2.CAP_PROP_FRAME_COUNT))}")

# FPS(Frames Per Second): 1초 동안 화면에 표시 되거나 처리 되는 프레임 수 (보통 30)
print(f"FPS:{cv2.CAP_PROP_FPS}")

while True:
    ret, frame = cap.read()
    if not ret: 
        break

    cv2.imshow("frame", frame)

    if cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()