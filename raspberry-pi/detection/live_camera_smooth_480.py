import cv2
import time
import threading
import numpy as np
from ai_edge_litert.interpreter import Interpreter

MODEL = "/home/black/balloon_yolo26n_480_w8a32.tflite"
SIZE = 480
CONF_THRESHOLD = 0.25
IOU_THRESHOLD = 0.45

lock = threading.Lock()
stop_event = threading.Event()

latest_frame = None
frame_id = 0
latest_detections = []
camera_fps = 0.0
detection_fps = 0.0


def capture_worker(cap):
    global latest_frame, frame_id, camera_fps

    count = 0
    start = time.perf_counter()

    while not stop_event.is_set():
        ok, frame = cap.read()
        if not ok:
            time.sleep(0.01)
            continue

        with lock:
            latest_frame = frame
            frame_id += 1

        count += 1
        elapsed = time.perf_counter() - start
        if elapsed >= 1.0:
            camera_fps = count / elapsed
            count = 0
            start = time.perf_counter()


def preprocess(frame):
    h, w = frame.shape[:2]
    scale = min(SIZE / w, SIZE / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))

    resized = cv2.resize(frame, (nw, nh))
    canvas = np.zeros((SIZE, SIZE, 3), dtype=np.uint8)

    left = (SIZE - nw) // 2
    top = (SIZE - nh) // 2
    canvas[top:top + nh, left:left + nw] = resized

    rgb = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)
    tensor = np.transpose(rgb, (2, 0, 1))[None, ...]
    tensor = np.ascontiguousarray(tensor, dtype=np.float32) / 255.0

    return tensor, scale, left, top


def decode(output, frame_shape, scale, left, top):
    h, w = frame_shape[:2]
    predictions = np.squeeze(output)[0:5].T if False else np.squeeze(output).T

    boxes = []
    scores = []

    for x, y, bw, bh, confidence in predictions:
        if confidence < CONF_THRESHOLD:
            continue

        cx = x * SIZE
        cy = y * SIZE
        box_w = bw * SIZE
        box_h = bh * SIZE

        bx = int(round(cx - box_w / 2))
        by = int(round(cy - box_h / 2))
        bwidth = int(round(box_w))
        bheight = int(round(box_h))

        boxes.append([bx, by, bwidth, bheight])
        scores.append(float(confidence))

    indices = cv2.dnn.NMSBoxes(
        boxes, scores, CONF_THRESHOLD, IOU_THRESHOLD
    )

    detections = []

    if len(indices) > 0:
        for idx in np.array(indices).flatten():
            bx, by, bw, bh = boxes[idx]

            x1 = int(round((bx - left) / scale))
            y1 = int(round((by - top) / scale))
            x2 = int(round((bx + bw - left) / scale))
            y2 = int(round((by + bh - top) / scale))

            x1 = max(0, min(w - 1, x1))
            y1 = max(0, min(h - 1, y1))
            x2 = max(0, min(w - 1, x2))
            y2 = max(0, min(h - 1, y2))

            if x2 > x1 and y2 > y1:
                detections.append(
                    (x1, y1, x2, y2, scores[idx])
                )

    return detections


def inference_worker(interpreter, input_details, output_details):
    global latest_detections, detection_fps

    last_frame_id = -1
    count = 0
    start = time.perf_counter()

    while not stop_event.is_set():
        with lock:
            if latest_frame is None or frame_id == last_frame_id:
                frame = None
            else:
                frame = latest_frame.copy()
                current_id = frame_id

        if frame is None:
            time.sleep(0.005)
            continue

        last_frame_id = current_id

        tensor, scale, left, top = preprocess(frame)
        interpreter.set_tensor(input_details[0]["index"], tensor)
        interpreter.invoke()

        output = interpreter.get_tensor(output_details[0]["index"])
        detections = decode(output, frame.shape, scale, left, top)

        with lock:
            latest_detections = detections

        count += 1
        elapsed = time.perf_counter() - start
        if elapsed >= 1.0:
            detection_fps = count / elapsed
            count = 0
            start = time.perf_counter()


def main():
    global latest_detections

    print("Loading 480x480 model...")
    interpreter = Interpreter(model_path=MODEL, num_threads=2)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    print("Model loaded.")
    print("Opening C270 camera...")

    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    print("Camera format:", int(cap.get(cv2.CAP_PROP_FOURCC)))
    print("Requested FPS: 30")
    print("Camera reported FPS:", cap.get(cv2.CAP_PROP_FPS))

    if not cap.isOpened():
        raise RuntimeError("Could not open camera /dev/video0")

    camera_thread = threading.Thread(
        target=capture_worker, args=(cap,), daemon=True
    )
    inference_thread = threading.Thread(
        target=inference_worker,
        args=(interpreter, input_details, output_details),
        daemon=True
    )

    camera_thread.start()
    inference_thread.start()

    smooth_boxes = []
    last_display_time = time.perf_counter()

    print("Live detection started. Press Q to quit.")

    try:
        while not stop_event.is_set():
            with lock:
                frame = None if latest_frame is None else latest_frame.copy()
                detections = list(latest_detections)

            if frame is None:
                time.sleep(0.01)
                continue

            now = time.perf_counter()
            dt = min(now - last_display_time, 0.1)
            last_display_time = now
            alpha = 1.0 - np.exp(-dt / 0.25)

            if detections:
                if len(smooth_boxes) != len(detections):
                    smooth_boxes = [
                        np.array(d[:4], dtype=np.float32)
                        for d in detections
                    ]
                else:
                    for i, detection in enumerate(detections):
                        target_box = np.array(detection[:4], dtype=np.float32)
                        smooth_boxes[i] += alpha * (target_box - smooth_boxes[i])

                for i, detection in enumerate(detections):
                    x1, y1, x2, y2 = smooth_boxes[i].astype(int)
                    confidence = detection[4]

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(
                        frame,
                        f"Balloon {confidence:.2f}",
                        (x1, max(20, y1 - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )
            else:
                smooth_boxes = []

            cv2.putText(
                frame, f"Camera FPS: {camera_fps:.1f}",
                (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2
            )
            cv2.putText(
                frame, f"Detection FPS: {detection_fps:.2f}",
                (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 255), 2
            )

            cv2.imshow("Balloon Detection - Smooth 480", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        stop_event.set()
        camera_thread.join(timeout=2)
        inference_thread.join(timeout=2)
        cap.release()
        cv2.destroyAllWindows()
        print("Stopped.")


if __name__ == "__main__":
    main()
