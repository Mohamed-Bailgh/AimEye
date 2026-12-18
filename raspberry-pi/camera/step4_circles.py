import os, time, subprocess
import cv2
import numpy as np

subprocess.run(["v4l2-ctl", "-d", "/dev/video0",
                "-c", "exposure_dynamic_framerate=0", "-c", "power_line_frequency=1"])

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

cv2.namedWindow("circles")
cv2.createTrackbar("sensitivity", "circles", 30, 80, lambda v: None)  # أقل = دوائر أكتر
cv2.createTrackbar("r min", "circles", 8, 100, lambda v: None)
cv2.createTrackbar("r max", "circles", 80, 200, lambda v: None)
out = os.path.expanduser("~/aimeye/test_media")
n, last = 0, time.time()

while True:
    ok, frame = cap.read()
    if not ok:
        break
    small = cv2.resize(frame, (320, 240))
    gray = cv2.GaussianBlur(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), (9, 9), 2)
    p1 = int(max(60, min(200, 1.3 * np.median(gray))))      # حد الحواف بيتظبط حسب سطوع الصورة
    sens = max(5, cv2.getTrackbarPos("sensitivity", "circles"))
    rmin = max(3, cv2.getTrackbarPos("r min", "circles"))
    rmax = max(rmin + 1, cv2.getTrackbarPos("r max", "circles"))
    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, dp=1.2, minDist=30,
                               param1=p1, param2=sens, minRadius=rmin, maxRadius=rmax)
    count = 0
    if circles is not None:
        for x, y, r in np.round(circles[0]).astype(int):
            cv2.circle(small, (x, y), r, (0, 255, 0), 2)
            cv2.circle(small, (x, y), 2, (0, 0, 255), 3)
            count += 1
    now = time.time()
    fps, last = 1.0 / max(now - last, 1e-3), now
    cv2.putText(small, f"circles: {count}  fps: {fps:.0f}", (5, 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.imshow("circles", small)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break
    if key == 32:
        n += 1
        cv2.imwrite(f"{out}/circles_{n}.jpg", small)
        print("saved", n)

cap.release()
cv2.destroyAllWindows()
