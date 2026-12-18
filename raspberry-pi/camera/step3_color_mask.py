import os, subprocess
import cv2
import numpy as np

# يثبّت إعدادات الكاميرا (بتتصفّر لما الكاميرا تتفصل)
subprocess.run(["v4l2-ctl", "-d", "/dev/video0",
                "-c", "exposure_dynamic_framerate=0", "-c", "power_line_frequency=1"])

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

cv2.namedWindow("camera")
cv2.createTrackbar("S min", "camera", 80, 255, lambda v: None)   # أقل قوة لون
cv2.createTrackbar("V min", "camera", 50, 255, lambda v: None)   # أقل سطوع
kernel = np.ones((5, 5), np.uint8)
out = os.path.expanduser("~/aimeye/test_media")
n = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break
    small = cv2.resize(frame, (320, 240))          # بنشتغل بحجم صغير للسرعة
    hsv = cv2.cvtColor(cv2.GaussianBlur(small, (5, 5), 0), cv2.COLOR_BGR2HSV)
    s_min = cv2.getTrackbarPos("S min", "camera")
    v_min = cv2.getTrackbarPos("V min", "camera")
    mask = cv2.inRange(hsv, (0, s_min, v_min), (179, 255, 255))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)    # يشيل النقط الصغيرة
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)   # يسد الفجوات
    cv2.imshow("camera", small)
    cv2.imshow("mask", mask)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:                                   # Esc للخروج
        break
    if key == 32:                                   # Space لحفظ الصورة والقناع
        n += 1
        cv2.imwrite(f"{out}/frame_{n}.jpg", small)
        cv2.imwrite(f"{out}/mask_{n}.png", mask)
        print("saved", n)

cap.release()
cv2.destroyAllWindows()
