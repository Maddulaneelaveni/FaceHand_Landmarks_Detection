import cv2
import mediapipe as mp
import time

print("Program started successfully with Python 3.10")

mp_holistic = mp.solutions.holistic
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
prev_time = 0

# ------------------ GESTURE RECOGNITION ------------------
def recognize_gesture(hand_landmarks):
    thumb_tip = hand_landmarks.landmark[4]
    index_tip = hand_landmarks.landmark[8]
    middle_tip = hand_landmarks.landmark[12]
    ring_tip = hand_landmarks.landmark[16]
    pinky_tip = hand_landmarks.landmark[20]

    thumb_ip = hand_landmarks.landmark[3]
    index_pip = hand_landmarks.landmark[6]
    middle_pip = hand_landmarks.landmark[10]
    ring_pip = hand_landmarks.landmark[14]
    pinky_pip = hand_landmarks.landmark[18]

    fingers = [
        thumb_tip.y < thumb_ip.y,
        index_tip.y < index_pip.y,
        middle_tip.y < middle_pip.y,
        ring_tip.y < ring_pip.y,
        pinky_tip.y < pinky_pip.y
    ]

    if all(fingers):
        return "Open Palm"
    elif not any(fingers):
        return "Fist"
    elif fingers[0] and not any(fingers[1:]):
        return "Thumbs Up"
    elif fingers[1] and fingers[2] and not fingers[3] and not fingers[4]:
        return "Peace"
    else:
        return "Unknown"

# ------------------ MAIN LOOP ------------------
with mp_holistic.Holistic(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as holistic:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = holistic.process(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        gesture_text = "No Hand Detected"

        # -------- FACE LANDMARKS (CLEAN CONTOURS) --------
        if results.face_landmarks:
            mp_drawing.draw_landmarks(
                image,
                results.face_landmarks,
                mp_holistic.FACEMESH_CONTOURS,
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=1),
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=1)
            )

        # -------- RIGHT HAND --------
        if results.right_hand_landmarks:
            mp_drawing.draw_landmarks(
                image,
                results.right_hand_landmarks,
                mp_holistic.HAND_CONNECTIONS
            )
            gesture_text = recognize_gesture(results.right_hand_landmarks)

        # -------- LEFT HAND --------
        if results.left_hand_landmarks:
            mp_drawing.draw_landmarks(
                image,
                results.left_hand_landmarks,
                mp_holistic.HAND_CONNECTIONS
            )
            gesture_text = recognize_gesture(results.left_hand_landmarks)

        # -------- FPS --------
        curr_time = time.time()
        fps = int(1 / (curr_time - prev_time)) if prev_time != 0 else 0
        prev_time = curr_time

        # -------- DISPLAY TEXT --------
        cv2.putText(image, f"Gesture: {gesture_text}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

        cv2.putText(image, f"FPS: {fps}", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Face & Hand Landmark Detection with Gestures", image)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
