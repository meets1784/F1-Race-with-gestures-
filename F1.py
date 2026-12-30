import cv2
import mediapipe as mp
import numpy as np
from pynput.keyboard import Controller

# ==============================
# CONFIGURATION
# ==============================
STEERING_DEADZONE = 9
SMOOTHING_FACTOR = 0.75

# Distance thresholds (you will tune these)
ACCEL_DISTANCE = 150   # Hands far apart → W
BRAKE_DISTANCE = 100   # Hands close together → S

# ==============================
# INITIALIZE
# ==============================
keyboard = Controller()
pressed_keys = set()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

previous_angle = 0
neutral_angle_offset = 0


# ==============================
# KEY CONTROL
# ==============================
def press(key):
    if key not in pressed_keys:
        keyboard.press(key)
        pressed_keys.add(key)

def release(key):
    if key in pressed_keys:
        keyboard.release(key)
        pressed_keys.remove(key)

def release_all():
    for key in list(pressed_keys):
        keyboard.release(key)
    pressed_keys.clear()


# ==============================
# ANGLE CALCULATION
# ==============================
def calculate_angle(w1, w2):
    global previous_angle

    raw_angle = np.degrees(np.arctan2(w2[1] - w1[1], w2[0] - w1[0]))
    raw_angle -= neutral_angle_offset

    smooth_angle = SMOOTHING_FACTOR * previous_angle + (1 - SMOOTHING_FACTOR) * raw_angle
    previous_angle = smooth_angle

    return smooth_angle


# ==============================
# MAIN LOOP
# ==============================
print("Press C to calibrate steering center")
print("Press ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    h, w, _ = frame.shape

    if result.multi_hand_landmarks and len(result.multi_hand_landmarks) == 2:
        wrists = []

        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            wrist = hand_landmarks.landmark[0]
            wrists.append((int(wrist.x * w), int(wrist.y * h)))

        if len(wrists) == 2:
            # Sort left and right hand
            wrists = sorted(wrists, key=lambda x: x[0])

            # ==============================
            # STEERING
            # ==============================
            angle = calculate_angle(wrists[0], wrists[1])

            cv2.line(frame, wrists[0], wrists[1], (0, 255, 0), 3)
            cv2.putText(frame, f"Angle: {int(angle)}",
                        (30, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 0, 255), 2)

            if abs(angle) < STEERING_DEADZONE:
                release('a')
                release('d')

            elif angle > 0:
                release('a')
                press('d')

            else:
                release('d')
                press('a')

            # ==============================
            # DISTANCE BASED ACCEL / BRAKE
            # ==============================
            distance = np.linalg.norm(
                np.array(wrists[0]) - np.array(wrists[1])
            )

            cv2.putText(frame, f"Distance: {int(distance)}",
                        (30, 90), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (255, 0, 0), 2)

            if distance > ACCEL_DISTANCE:
                press('w')
                release('s')

            elif distance < BRAKE_DISTANCE:
                press('s')
                release('w')

            else:
                release('w')
                release('s')

    else:
        release_all()

    cv2.imshow("F1 Gesture Controller", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        neutral_angle_offset = previous_angle
        print("Steering calibrated")

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
release_all()
