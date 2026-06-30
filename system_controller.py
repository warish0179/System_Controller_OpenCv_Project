import cv2
import mediapipe as mp
import pyautogui
import math
from screeninfo import get_monitors
import numpy as np

# Safeguards to prevent the mouse from getting stuck
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Get Primary Monitor Resolution
monitor = get_monitors()[0]
screen_w, screen_h = monitor.width, monitor.height

# Initialize Webcam
cap = cv2.VideoCapture(0)

# Create Pinned Window Properties (Always on Top)
window_name = "AI Floating Controller"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
cv2.resizeWindow(window_name, 320, 240)

# Cursor Smoothing Variables
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0
smoothing = 3  # Lower values mean faster cursor tracking

# --- FRAME PADDING FOR CORNER ACCESSIBILITY ---
# This creates a virtual tracking zone inside the frame. 
# Reaching the edge of this internal box pushes the cursor to the absolute edge of your monitor screen.
frame_padding = 60 

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Mirror the frame horizontally
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Draw the active bounding box visual on screen
    cv2.rectangle(frame, (frame_padding, frame_padding), (w - frame_padding, h - frame_padding), (255, 0, 0), 2)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark

            # Finger landmark IDs for tracking Fist (Muthi)
            finger_tips = [8, 12, 16, 20]
            finger_joints = [6, 10, 14, 18]
            
            fingers_folded = []
            for tip, joint in zip(finger_tips, finger_joints):
                if landmarks[tip].y > landmarks[joint].y:
                    fingers_folded.append(True)
                else:
                    fingers_folded.append(False)

            # --- GESTURE 1: MOVE MOUSE VIA FIST (MUTHI) ---
            if all(fingers_folded):
                cv2.putText(frame, "Moving", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                
                # Get the pixel coordinates of the Wrist (Landmark 0)
                wrist_x = int(landmarks[0].x * w)
                wrist_y = int(landmarks[0].y * h)
                
                # Dynamic coordinate interpolation mapping to monitor corners
                target_x = np.interp(wrist_x, [frame_padding, w - frame_padding], [0, screen_w])
                target_y = np.interp(wrist_y, [frame_padding, h - frame_padding], [0, screen_h])
                
                # Linear smoothing calculation
                curr_x = prev_x + (target_x - prev_x) / smoothing
                curr_y = prev_y + (target_y - prev_y) / smoothing
                
                # Enforce screen boundaries
                curr_x = max(0, min(screen_w - 1, curr_x))
                curr_y = max(0, min(screen_h - 1, curr_y))
                
                pyautogui.moveTo(int(curr_x), int(curr_y))
                prev_x, prev_y = curr_x, curr_y
            
            else:
                # --- ACTIONS ON OPEN HAND ---
                cv2.putText(frame, "Ready", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                idx_x, idx_y = int(landmarks[8].x * w), int(landmarks[8].y * h)
                mid_x, mid_y = int(landmarks[12].x * w), int(landmarks[12].y * h)
                thmb_x, thmb_y = int(landmarks[4].x * w), int(landmarks[4].y * h)

                # Left Click (Pinch Index & Thumb)
                left_click_dist = math.hypot(idx_x - thmb_x, idx_y - thmb_y)
                if left_click_dist < 25:
                    pyautogui.click()
                    cv2.putText(frame, "Left Click!", (15, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    pyautogui.sleep(0.3)  # Small delay to prevent unintentional double clicks

                # Right Click (Pinch Middle & Thumb)
                right_click_dist = math.hypot(mid_x - thmb_x, mid_y - thmb_y)
                if right_click_dist < 25:
                    pyautogui.rightClick()
                    cv2.putText(frame, "Right Click!", (15, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    pyautogui.sleep(0.3)

    cv2.imshow(window_name, frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()