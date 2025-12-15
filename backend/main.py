from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import cv2

from app.known_faces import load_known_faces
from app.face_recognition_utils import recognize_faces
from app.attendance import mark_entry, mark_exit

app = FastAPI(title="Professional Face Attendance System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

known_encodings, known_names = load_known_faces()

@app.post("/recognize")
async def recognize(
    action: str = Form(...),  # entry | exit
    file: UploadFile = File(...)
):
    image_bytes = await file.read()
    image_array = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if frame is None:
        return {"status": "error", "message": "Invalid image"}

    faces = recognize_faces(frame, known_encodings, known_names)
    messages = []

    for face in faces:
        if face["name"] != "Unknown":
            if action == "entry":
                result = mark_entry(face["name"])
            else:
                result = mark_exit(face["name"])

            messages.append(result["message"])

    return {
        "status": "success",
        "faces": faces,
        "messages": messages
    }
