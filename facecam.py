"""Detect faces from a webcam using OpenCV."""

import argparse
import cv2


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect faces from a webcam.")
    parser.add_argument("--camera", type=int, default=0, help="Camera device index")
    args = parser.parse_args()

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        print(f"Unable to open camera device {args.camera}.")
        return 1

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("Unable to read a frame from the camera.")
                return 1

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
            )
            for x, y, width, height in faces:
                cv2.rectangle(
                    frame, (x, y), (x + width, y + height), (255, 0, 0), 2
                )

            cv2.imshow("Face Detection - press q to quit", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                return 0
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    raise SystemExit(main())
