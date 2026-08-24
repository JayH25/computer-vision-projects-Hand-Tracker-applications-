# Hand Gesture Control Project

This project uses your webcam to detect your hand and control things with gestures.

## 1. Set up on your local system

### Install Python
Make sure Python is installed.

Check:
```bash
python --version
```

### Create a virtual environment
Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### Install dependencies
```bash
pip install opencv-python mediapipe numpy autopy pycaw
```

### Open the project folder
Go to the folder where the project files are saved.

---

## 2. How to use this project

### Run the basic hand tracking app
```bash
python HandTrackingMin.py
```

This opens your webcam and shows hand landmarks on the screen.

### Run the project demo
```bash
python ProjectDemo.py
```

This is a simple demo for detecting and displaying hand points.

### Run the virtual mouse
```bash
python VirtualMouse.py
```

Use it like this:
- Index finger up: move the mouse cursor
- Index + middle finger close: click
- Thumb + index finger pinch: drag

### Run the volume control app
```bash
python VolumeHandControl.py
```

This changes system volume based on the distance between your thumb and index finger.

---

## 3. Important usage tips

- Keep your hand clearly visible in front of the webcam
- Use good lighting
- Keep the camera stable
- Press q to quit any app

If the webcam is not working, try changing camera index from 0 to 1 in the script:
```python
cap = cv2.VideoCapture(0)
```

---

## 4. Project files

- HandTrackingMin.py - basic hand detection
- ProjectDemo.py - landmark demo
- HandTrackingModule.py - reusable tracking logic
- VirtualMouse.py - mouse control using gestures
- VolumeHandControl.py - volume control using hand distance

This is enough for setup and use.

## License

This project is intended for learning and personal use.

## Ready to Explore More?

You can now experiment by modifying the gestures, adding new actions, or building your own custom hand-control app.

If you want, you can also extend this project to:
- draw on the screen with your finger
- control slides in a presentation
- open apps with specific gestures
- build a smart sign-language recognizer

This project is a strong starting point for creative computer vision ideas.
