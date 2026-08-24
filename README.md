# Hand Gesture Control Project

Welcome to the Hand Gesture Control Project! This project uses computer vision and real-time hand tracking to let you control your computer using hand gestures. It is built with Python, OpenCV, and MediaPipe, and it demonstrates how a webcam can detect hand movements and translate them into actions such as moving the mouse, controlling system volume, and tracking hand landmarks.

This is a great beginner-friendly computer vision project for learning how to work with image processing, webcam input, and gesture recognition in real time.

## Project Overview

The project focuses on detecting human hand landmarks from a live camera feed and using those landmarks to trigger actions. In simple terms, the code tracks your fingers and hands, calculates their positions, and then performs tasks based on specific gestures.

Examples of what this project can do:
- Detect a hand in real time using a webcam
- Show landmark points on the hand
- Move the mouse cursor with the index finger
- Click using finger gestures
- Control system volume using thumb and index finger distance
- Explore hand tracking logic through simple demos

## Why This Project Is Useful

This project is useful for learning:
- Python programming
- OpenCV for image and video processing
- MediaPipe hand landmark detection
- Real-time gesture recognition
- Basic human-computer interaction

It is also a strong foundation for creating smart AI/vision applications in the future.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Autopy
- PyCaw

## Project Files

Here is what each file does:

- HandTrackingMin.py: simple webcam hand detection demo
- HandTrackingModule.py: reusable hand detection module with helper functions
- ProjectDemo.py: basic demonstration of hand landmark tracking
- VirtualMouse.py: controls the mouse using finger gestures
- VolumeHandControl.py: adjusts system volume using hand distance

## Local Setup Guide

Follow these steps carefully if you are setting it up on your own computer.

### 1. Install Python

Make sure Python is installed on your system.

Recommended version:
- Python 3.9 to 3.11

Check if Python is installed:

```bash
python --version
```

If Python is not installed, download it from the official Python website and install it.

### 2. Create a Project Folder

Open a terminal or command prompt and create a folder for the project:

```bash
mkdir hand-gesture-control
cd hand-gesture-control
```

### 3. Clone or Download the Project

If you have the project files already, place them inside this folder.

### 4. Create a Virtual Environment (Recommended)

This keeps your project dependencies isolated.

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 5. Install Required Packages

Install all the required libraries:

```bash
pip install opencv-python mediapipe numpy autopy pycaw
```

If installation issues happen, upgrade pip first:

```bash
python -m pip install --upgrade pip
```

### 6. Verify Camera Access

Your computer must have a working webcam. If the camera is blocked or not detected, make sure no other app is using it.

## How to Run the Project

Once the environment is ready, open your terminal inside the project folder and run the script you want.

### 1. Run the Basic Hand Tracking Demo

```bash
python HandTrackingMin.py
```

This opens the webcam and shows hand landmarks on the screen.

Press:
- q to quit

### 2. Run the Basic Landmark Demo

```bash
python ProjectDemo.py
```

This script prints finger or hand landmark positions and displays the webcam view.

### 3. Run the Virtual Mouse Demo

```bash
python VirtualMouse.py
```

This allows you to control the mouse with your hand.

Gesture controls:
- Index finger up and other fingers closed: move the mouse cursor
- Index finger + middle finger together: trigger a click
- Thumb and index finger pinch: drag/select action

### 4. Run the Volume Control Demo

```bash
python VolumeHandControl.py
```

This adjusts the system volume based on the distance between your thumb and index finger.

Gesture idea:
- Move your thumb and index finger farther apart to increase the volume
- Bring them closer together to decrease the volume

## How to Use This Project

### Webcam Setup

When you run any script:
- allow camera access
- keep your hand visible in front of the webcam
- use good lighting for better detection

### Hand Detection Tips

For best results:
- Keep your hand in the center of the frame
- Avoid too much background clutter
- Use clear lighting
- Make sure your fingers are separated clearly

### Common Usage Flow

1. Open the project folder in a terminal
2. Activate your virtual environment
3. Run the Python script you want
4. Keep your hand in front of the webcam
5. Use gestures to trigger actions
6. Press q to exit the application

## Beginner-Friendly Explanation of the Main Logic

The program uses MediaPipe to detect 21 hand landmarks. Each finger tip and finger joint is given a coordinate in the video frame.

The code then checks:
- where each finger is located
- whether a finger is open or closed
- the distance between two points such as the thumb and index finger

Based on this information, the project decides what action to trigger.

For example:
- if the index finger is up, the mouse moves
- if the index and middle fingers are close together, a click occurs
- if the thumb and index finger distance changes, volume changes

## Important Notes

- Some features depend on your system and camera quality.
- Volume control works best on Windows because the project uses PyCaw.
- If you are using a different camera, change the camera index in the script if necessary.

Example:

```python
cap = cv2.VideoCapture(0)
```

If your webcam is not recognized, try:

```python
cap = cv2.VideoCapture(1)
```

## Troubleshooting

### ModuleNotFoundError

If you see missing package errors, run:

```bash
pip install opencv-python mediapipe numpy autopy pycaw
```

### Camera Not Opening

Try changing the camera index:
- 0 is usually the built-in webcam
- 1 may be an external camera

### Slow Performance

- Reduce the webcam resolution
- Use good lighting
- Run the project on a computer with enough performance

### Virtual Environment Not Activated

If commands are not working, make sure your virtual environment is active before running scripts.

## Final Notes

This project is a beginner-friendly but powerful introduction to computer vision and hand gesture control. With a webcam and a few Python libraries, you can build interactive applications that respond to your hand movements in real time.

It is a perfect starting point for anyone interested in:
- AI
- Computer vision
- Human-computer interaction
- Gesture-based interfaces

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
