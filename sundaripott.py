import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
# Use static_image_mode=False and some sensible defaults for webcam
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    height, width = frame.shape[:2]

    # Convert color format
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for landmarks in results.multi_face_landmarks:
            # draw mesh (your original)
            # mp_drawing.draw_landmarks(
            #     frame,
            #     landmarks,
            #     mp_face_mesh.FACEMESH_TESSELATION,
            #     landmark_drawing_spec=None,
            # )

            # --- Compute a forehead point from the face bounding box ---
            xs = [int(p.x * width) for p in landmarks.landmark]
            ys = [int(p.y * height) for p in landmarks.landmark]

            xmin, xmax = min(xs), max(xs)
            ymin, ymax = min(ys), max(ys)

            # forehead_x: center of the face bounding box
            forehead_x = int((xmin + xmax) / 2)

            # forehead_y: a bit below the top (tweak the fraction to move bindi up/down)
            # 0.12 is a reasonable starting value; increase to move down, decrease to move up
            forehead_y = int(ymin + 0.12 * (ymax - ymin))

            # Clamp to image boundaries just in case
            forehead_x = max(0, min(width - 1, forehead_x))
            forehead_y = max(0, min(height - 1, forehead_y))

            # --- Bindi appearance (tweak these) ---
            # radius relative to face width
            face_width = xmax - xmin
            radius = max(2, int(face_width * 0.03))  # tweak 0.03 for bigger/smaller

            # Colors are in BGR. Example: red bindi with a thin black border.
            bindi_color = (0, 0, 255)       # red
            border_color = (0, 0, 0)        # black

            # Draw border (slightly larger)
            cv2.circle(frame, (forehead_x, forehead_y), radius + 2, border_color, -1)
            # Draw bindi
            cv2.circle(frame, (forehead_x, forehead_y), radius, bindi_color, -1)

            # Optionally draw a small highlight (white) to look shiny
            highlight_radius = max(1, radius // 3)
            cv2.circle(frame, (forehead_x - highlight_radius, forehead_y - highlight_radius),
                       highlight_radius, (255, 255, 255), -1)

    cv2.imshow('Face Landmarks with Bindi', frame)
    # small wait; you can replace with waitKey(1) if you want
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

    if cv2.getWindowProperty('Face Landmarks with Bindi', cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()