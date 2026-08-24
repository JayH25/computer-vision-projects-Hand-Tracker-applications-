import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy

# Webcam size
wCam, hCam = 640, 480
frameR = 100   # Frame Reduction
smoothening = 8

pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

# Use a single hand for control
hand_detector = htm.handDetector(maxHands=1)

# Screen size for moving the cursor across the display
wScr, hScr = autopy.screen.size()

dragging = False

while True:
    success, img = cap.read()
    if not success:
        break

    img = hand_detector.findHands(img)
    lmList, bbox = hand_detector.findPosition(img)

    if len(lmList) != 0:
        # Index and middle finger tip positions
        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]

        fingers = hand_detector.fingersUp()

        # Draw active tracking region
        cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)

        # Move mouse with index finger up
        if fingers[1] == 1 and fingers[2] == 0:
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))

            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            autopy.mouse.move(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # Click with index + middle finger close together
        if fingers[1] == 1 and fingers[2] == 1:
            length, img, lineInfo = hand_detector.findDistance(8, 12, img)
            if length < 40:
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                autopy.mouse.click()

        # Drag with thumb + index finger pinch
        pinch_len, img, _ = hand_detector.findDistance(4, 8, img)
        if pinch_len < 40 and not dragging:
            autopy.mouse.toggle(down=True)
            dragging = True
        elif pinch_len >= 40 and dragging:
            autopy.mouse.toggle(down=False)
            dragging = False

    cTime = time.time()
    fps = 1 / (cTime - pTime) if pTime != 0 else 0
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
