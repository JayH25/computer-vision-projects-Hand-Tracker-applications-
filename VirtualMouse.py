import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy

# Webcam size
wCam, hCam = 640, 480
frameR = 100   # Frame Reduction
smoothening = 8  # Keep your original smoothing

pTime = 0
plocX, plocY = 0, 0  # Previous location
clocX, clocY = 0, 0  # Current location

cap = cv2.VideoCapture(0)
e  # state for thumb-index drag

while True:cap.set(3, wCam)
cap.set(4, hCam)
detector = htm.handDetector(maxHands=1)
wScr, hScr = autopy.screen.size()

dragging = Fals
    # 1. Find hand Landmarks
    success, img = cap.read()
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    if len(lmList) != 0:
        # Index, middle, and thumb tip positions
        x1, y1 = lmList[8][1:]   # index finger tip
        x2, y2 = lmList[12][1:]  # middle finger tip
        x0, y0 = lmList[4][1:]   # thumb tip

        # Check which fingers are up
        fingers = detector.fingersUp()

        # Draw rectangle for the active region
        cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

        # ---- MOVE: Only index up ----
        if fingers[1] == 1 and fingers[2] == 0:
            # Convert coordinates
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))

            # Smooth the values
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            # Move mouse
            autopy.mouse.move(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # ---- CLICK: Index + middle pinch ----
        if fingers[1] == 1 and fingers[2] == 1:
            length, img, lineInfo = detector.findDistance(8, 12, img)
            if length < 40:  # distance threshold for click
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                autopy.mouse.click()

        # ---- DRAG/SELECT: Index + thumb pinch ----
        pinch_len, img, _ = detector.findDistance(4, 8, img)
        if pinch_len < 40 and not dragging:  # start drag
            autopy.mouse.toggle(down=True)
            dragging = True
        elif pinch_len >= 40 and dragging:   # release drag
            autopy.mouse.toggle(down=False)
            dragging = False

    # Frame rate display
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
