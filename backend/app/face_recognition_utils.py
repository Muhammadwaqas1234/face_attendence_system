import face_recognition
import numpy as np
import cv2

THRESHOLD = 0.55

def recognize_faces(frame, known_encodings, known_names):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    small = cv2.resize(rgb, (0, 0), fx=0.25, fy=0.25)

    locations = face_recognition.face_locations(small)
    encodings = face_recognition.face_encodings(small, locations)

    results = []

    for (top, right, bottom, left), encoding in zip(locations, encodings):
        distances = face_recognition.face_distance(known_encodings, encoding)
        best = np.argmin(distances)
        distance = distances[best]

        name = known_names[best] if distance < THRESHOLD else "Unknown"
        confidence = round((1 - distance) * 100, 2)

        results.append({
            "name": name,
            "confidence": confidence,
            "box": {
                "x": left * 4,
                "y": top * 4,
                "w": (right - left) * 4,
                "h": (bottom - top) * 4
            }
        })

    return results
