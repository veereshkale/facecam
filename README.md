# FaceCam

A Python OpenCV desktop application that uses a webcam to detect faces and draw bounding boxes.

## Features
- Configurable webcam device index
- Haar Cascade face detection
- Camera-open and frame-read error handling
- Press `q` to exit

## Technologies
Python and OpenCV.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python facecam.py
```

Use `python facecam.py --camera 1` for a different camera.

On macOS, grant camera access to the terminal or Python application in Privacy & Security settings. On Linux, allow the user access to the camera device. Close other camera applications before starting.

## Screenshot

Not included: no camera device is available in this environment to capture a genuine runtime screenshot.
