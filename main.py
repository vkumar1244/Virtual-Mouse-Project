import cv2
import time
import pyautogui
import numpy as np
from hand_tracking.hand_detector import HandDetector
from controllers.mouse_controller import MouseController
from config import*

cap = cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

detector = HandDetector()
mouse = MouseController()

clickDelay = 0.30
lastClickTime = 0

prevTime = 0

dragging = False
dragStarted = False

dragDelay = 0.20
dragStartTime = 0

dragToggleDelay = 0.50
lastDragToggle = 0

currentGesture = "IDLE"

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    img = detector.findHands(img)
    cv2.rectangle(
        img,
        (FRAME_REDUCTION, FRAME_REDUCTION),
        (CAM_WIDTH - FRAME_REDUCTION,
        CAM_HEIGHT - FRAME_REDUCTION),
        (255, 0, 255),
        2
    )

    lmList = detector.findPosition(img)

    if len(lmList) != 0:
            
            # Get index fingertip
            x1, y1 = lmList[8][1:]

            # Get finger states
            fingers = detector.fingersUp(lmList)


            # ---------------- MOVE ----------------

            if fingers == [0,1,0,0,0]:

                currentGesture = "DRAGGING" if dragging else "MOVE"

                mouse.move(x1, y1)

                radius = 16 if dragging else 12

                color = (0,255,255) if dragging else (255,0,255)

                cv2.circle(
                    img,
                    (x1,y1),
                    radius,
                    color,
                    cv2.FILLED
                )

# ---------------- DRAG TOGGLE ----------------

            elif fingers == [0,0,0,0,1]:

                currentGesture = "DRAG MODE"

                currentTime = time.time()

                if currentTime - lastDragToggle > dragToggleDelay:

                    if dragging:

                        mouse.mouseUp()

                        dragging = False

                    else:

                        mouse.mouseDown()

                        dragging = True

                    lastDragToggle = currentTime

            # ---------------- LEFT CLICK ----------------
            elif fingers == [0,1,1,0,0] and not dragging:

                currentGesture = "LEFT CLICK"

                length = detector.findDistance(8,12,img,lmList)

                if length < 35:

                    currentTime = time.time()

                    if currentTime-lastClickTime > clickDelay:

                        mouse.leftClick()

                        lastClickTime = currentTime

            # ---------------- RIGHT CLICK ----------------
            elif fingers == [0,1,1,1,0] and not dragging:

                currentGesture = "RIGHT CLICK"

                currentTime = time.time()

                if currentTime-lastClickTime > clickDelay:

                    mouse.rightClick()

                    lastClickTime = currentTime

            # ---------------- DOUBLE CLICK ----------------
            elif fingers == [0,1,1,1,1] and not dragging:

                currentGesture = "DOUBLE CLICK"

                currentTime = time.time()

                if currentTime-lastClickTime > clickDelay:

                    mouse.doubleClick()

                    lastClickTime = currentTime

            

            # ---------------- SCROLL UP ----------------

            elif fingers == [0,0,0,1,1] and not dragging:

                currentGesture = "SCROLL UP"

                pyautogui.scroll(80)

            # ---------------- SCROLL DOWN ----------------

            elif fingers == [0,0,1,1,1] and not dragging:

                if dragging:
                    mouse.mouseUp()
                    dragging = False

                currentGesture = "SCROLL DOWN"

                pyautogui.scroll(-80)




            # ---------------- IDLE ----------------

            else:
                currentGesture="IDLE"

    else:

            if dragging:

                mouse.mouseUp()

                dragging = False

            currentGesture = "NO HAND"



            
    currentTime = time.time()

    fps = 1 / (currentTime - prevTime)

    prevTime = currentTime

    # ---------------- CONTROL PANEL ----------------

    cv2.rectangle(img, (10,10), (310,180), (35,35,35), -1)

    cv2.rectangle(img, (10,10), (310,180), (255,255,255), 2)

    cv2.putText(
        img,
        "AI VIRTUAL MOUSE v1.0",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        img,
        f"Gesture : {currentGesture}",
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        img,
        f"FPS : {int(fps)}",
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    handStatus = "DETECTED" if len(lmList) != 0 else "NOT DETECTED"

    color = (0,255,0) if len(lmList)!=0 else (0,0,255)

    cv2.putText(
        img,
        f"HAND : {handStatus}",
        (20,140),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        color,
        2
    )

    if dragging:
        statusColor = (0,255,255)
    elif currentGesture!="IDLE":
        statusColor = (0,255,0)
    else:
        statusColor = (0,0,255)

    cv2.circle(img, (285,160), 10, statusColor, -1)

    cv2.putText(
        img,
        "STATUS",
        (185,165),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    cv2.imshow("AI Virtual Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
