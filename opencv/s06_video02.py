import cv2
import sys
import os

# VideoCapture
cap = cv2.VideoCapture("./videos/cat.mp4")

if not cap.isOpened():
    print("동영상을 불러올 수 없습니다.")
    sys.exit()

frame_idx = 0

while True:
    ## 프레임 읽고 없으면 종료 
    ret , frame = cap.read()
    if not ret:
        break

    ## 프레임 읽을 때 마다 1씩 늘림 
    frame_idx += 1
    # 고정 텍스트 출력 
    cv2.putText(
        frame,
        "River cat",
        (30, 50),
        cv2.FONT_HERSHEY_DUPLEX,
        1,
        (0, 0, 255)
    )

    info_text = f"Frame: {frame_idx}"
    print(info_text)

    cv2.imshow("frame", frame)

    if  cv2.waitKey(10) == 27:
        break

cap.release()
cv2.destroyAllWindows()