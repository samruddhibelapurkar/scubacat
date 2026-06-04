import cv2
import mediapipe as mp
import numpy as np
from PIL import Image, ImageSequence

# ===== LOAD GIF =====
gif = Image.open(r"C:\Users\HP\OneDrive\Desktop\dancing_cat.gif")

gif_frames = []
for frame in ImageSequence.Iterator(gif):
    frame = frame.convert("RGBA")
    gif_frames.append(np.array(frame))

frame_index = 0


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# ===== CAMERA =====
cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    hand_found = False

    if results.multi_hand_landmarks:

        hand_found = True

        for hand_landmarks in results.multi_hand_landmarks:

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Palm center
            x = int(hand_landmarks.landmark[9].x * w)
            y = int(hand_landmarks.landmark[9].y * h)

            # Current GIF frame
            gif_frame = gif_frames[frame_index]

            gif_frame = cv2.resize(
                gif_frame,
                (180, 180)
            )

            gh, gw = gif_frame.shape[:2]

            # Place cat BESIDE hand
            cat_x = x + 120
            cat_y = y - 80

            # Keep inside screen
            cat_x = min(max(0, cat_x), w - gw)
            cat_y = min(max(0, cat_y), h - gh)

            alpha = gif_frame[:, :, 3] / 255.0

            for c in range(3):
                frame[
                    cat_y:cat_y+gh,
                    cat_x:cat_x+gw,
                    c
                ] = (
                    alpha * gif_frame[:, :, c]
                    + (1 - alpha)
                    * frame[
                        cat_y:cat_y+gh,
                        cat_x:cat_x+gw,
                        c
                    ]
                )

            frame_index = (frame_index + 1) % len(gif_frames)

    # If hand not detected -> cat disappears automatically

    cv2.imshow("Hand Tracking Cat", frame)

    key = cv2.waitKey(30)

    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()