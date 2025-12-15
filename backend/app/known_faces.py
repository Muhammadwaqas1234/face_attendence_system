import os
import face_recognition
import cv2

KNOWN_FACES_DIR = "data/known_faces"

def load_known_faces():
    encodings = []
    names = []

    for person in os.listdir(KNOWN_FACES_DIR):
        person_path = os.path.join(KNOWN_FACES_DIR, person)
        if not os.path.isdir(person_path):
            continue

        for img_name in os.listdir(person_path):
            img_path = os.path.join(person_path, img_name)
            try:
                img = face_recognition.load_image_file(img_path)
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                enc = face_recognition.face_encodings(img)

                if enc:
                    encodings.append(enc[0])
                    names.append(person)
            except:
                pass

    return encodings, names
