import cv2
import mediapipe as mp
import sqlite3
import os
import pygame
import time

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = None
detection_state = {"persistent_detection": False}
current_gesture = "raise_right_hand"
detected_once = False

pygame.mixer.init()
correct_sound = pygame.mixer.Sound("D:\Project\gesture_captcha_project\static\success.mp3")

# SQLite setup
conn = sqlite3.connect("captcha.db", check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS attempts (
                timestamp TEXT,
                gesture TEXT
            )''')
conn.commit()

def log_attempt(gesture):
    from datetime import datetime
    timestamp = datetime.now().isoformat(timespec='seconds')
    c.execute("INSERT INTO attempts VALUES (?, ?)", (timestamp, gesture))
    conn.commit()

def get_current_gesture():
    return current_gesture

def set_new_gesture(gesture):
    global current_gesture, detected_once
    current_gesture = gesture
    detection_state["persistent_detection"] = False
    detected_once = False

def start_camera():
    global cap
    if cap is None or not cap.isOpened():
        cap = cv2.VideoCapture(0)

def generate_frame():
    global cap, current_gesture, detection_state, detected_once
    start_camera()

    while True:
        success, raw_frame = cap.read()
        if not success:
            continue

        detect_frame = raw_frame.copy()
        display_frame = cv2.flip(raw_frame, 1)

        rgb = cv2.cvtColor(detect_frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        local_detection = False
        if results.pose_landmarks:
            mp_draw.draw_landmarks(display_frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            landmarks = results.pose_landmarks.landmark
            h, w, _ = detect_frame.shape

            def get_lm(name):
                lm = landmarks[mp_pose.PoseLandmark[name].value]
                return int(lm.x * w), int(lm.y * h)

            if current_gesture == 'raise_right_hand':
                rw, re, rs = get_lm("RIGHT_WRIST"), get_lm("RIGHT_ELBOW"), get_lm("RIGHT_SHOULDER")
                if rw[1] < re[1] - 40 and rw[1] < rs[1] - 20:
                    local_detection = True

            elif current_gesture == 'raise_left_hand':
                lw, le, ls = get_lm("LEFT_WRIST"), get_lm("LEFT_ELBOW"), get_lm("LEFT_SHOULDER")
                if lw[1] < le[1] - 40 and lw[1] < ls[1] - 20:
                    local_detection = True

            elif current_gesture == 'raise_both_hands':
                lw, le, ls = get_lm("LEFT_WRIST"), get_lm("LEFT_ELBOW"), get_lm("LEFT_SHOULDER")
                rw, re, rs = get_lm("RIGHT_WRIST"), get_lm("RIGHT_ELBOW"), get_lm("RIGHT_SHOULDER")
                if (lw[1] < le[1] - 40 and lw[1] < ls[1] - 20) and (rw[1] < re[1] - 40 and rw[1] < rs[1] - 20):
                    local_detection = True

            elif current_gesture == 'turn_head_left':
                ls, rs = get_lm("LEFT_SHOULDER"), get_lm("RIGHT_SHOULDER")
                shoulder_mid = (ls[0] + rs[0]) / 2
                shoulder_width = abs(rs[0] - ls[0])
                nose = get_lm("NOSE")
                if nose[0] > shoulder_mid + 0.3 * shoulder_width:
                    local_detection = True

            elif current_gesture == 'turn_head_right':
                ls, rs = get_lm("LEFT_SHOULDER"), get_lm("RIGHT_SHOULDER")
                shoulder_mid = (ls[0] + rs[0]) / 2
                shoulder_width = abs(rs[0] - ls[0])
                nose = get_lm("NOSE")
                if nose[0] < shoulder_mid - 0.3 * shoulder_width:
                    local_detection = True

        if local_detection and not detected_once:
            detection_state["persistent_detection"] = True
            detected_once = True
            correct_sound.play()
            log_attempt(current_gesture)
            time.sleep(2)  # allow sound and redirect to complete
            os._exit(0)

        if detection_state["persistent_detection"]:
            cv2.putText(display_frame, "✅ Correct Gesture!", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 200, 0), 3)
        else:
            cv2.putText(display_frame, "❌ Not Detected", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

        status_text = f"Gesture: {current_gesture.replace('_', ' ').title()}"
        cv2.putText(display_frame, status_text, (30, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        _, buffer = cv2.imencode('.jpg', display_frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
