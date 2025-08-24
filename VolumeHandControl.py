import cv2
import mediapipe as mp
import numpy as np
import math
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Initialize MediaPipe hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# Initialize webcam
cap = cv2.VideoCapture(0)

# Initialize system volume control
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))

# Volume scalar range is 0.0 (mute) to 1.0 (max)
min_threshold = 0.1  # 10%
max_threshold = 0.9  # 90%

with mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7) as hands:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb_frame)

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                h, w, _ = frame.shape
                # Thumb tip (4), Index tip (8)
                x1, y1 = int(hand_landmarks.landmark[4].x * w), int(hand_landmarks.landmark[4].y * h)
                x2, y2 = int(hand_landmarks.landmark[8].x * w), int(hand_landmarks.landmark[8].y * h)

                # Draw line & circles
                cv2.circle(frame, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
                cv2.circle(frame, (x2, y2), 10, (255, 0, 0), cv2.FILLED)
                cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

                # Calculate distance between thumb and index
                distance = math.hypot(x2 - x1, y2 - y1)

                # Map distance to volume scalar between min_threshold and max_threshold
                vol_scalar = np.interp(distance, [20, 200], [min_threshold, max_threshold])

                # Clamp to ensure it stays within 10% and 90%
                vol_scalar = max(min_threshold, min(vol_scalar, max_threshold))

                # Set system volume
                volume.SetMasterVolumeLevelScalar(vol_scalar, None)

                # Show percentage on screen
                vol_percent = int(np.interp(vol_scalar, [min_threshold, max_threshold], [10, 90]))
                cv2.putText(frame, f'Vol: {vol_percent}%', (30, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow('Volume Control', frame)
        if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
            break

cap.release()
cv2.destroyAllWindows()
