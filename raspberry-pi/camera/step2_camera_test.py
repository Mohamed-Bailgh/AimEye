import os, time
import cv2

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    raise SystemExit("Camera not opened")

show = bool(os.environ.get("DISPLAY"))
start, frames, saved = time.time(), 0, False

while time.time() - start < 10:          # يشتغل 10 ثواني ويقفل لوحده
    ok, frame = cap.read()
    if not ok:
        print("Failed to read a frame")
        break
    frames += 1
    if not saved:
        print("Frame size:", frame.shape[1], "x", frame.shape[0])
        cv2.imwrite(os.path.expanduser("~/aimeye/test_media/snapshot.jpg"), frame)
        saved = True
    if show:
        cv2.imshow("camera test", frame)
        cv2.waitKey(1)

elapsed = time.time() - start
print("Frames:", frames, "| Average FPS: %.1f" % (frames / elapsed))
cap.release()
cv2.destroyAllWindows()
