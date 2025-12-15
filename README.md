# 🎯 Face Recognition Attendance System (FastAPI)

A **professional face recognition–based attendance system** built with **FastAPI and Computer Vision**, designed to work like a **real office attendance system**.

This system supports **multiple entry and exit sessions per user in a single day** and automatically calculates the **total time spent in the office**.

---

## 🚀 Features

* 👤 Face recognition using **OpenCV & face_recognition**
* ⚡ High-performance backend with **FastAPI**
* ⏱ Multiple **entry & exit sessions per day**
* 📊 Automatic **total daily working time calculation**
* 🖥️ Full-screen professional dashboard (no scrolling)
* 📁 CSV-based attendance storage (DB-ready architecture)
* 🌐 Frontend & backend fully decoupled
* 🔐 CORS-enabled API for easy integration

---

## 🧠 System Logic (Office-Style)

* User can **enter and exit multiple times per day**
* Each exit updates **total time spent that day**
* Exit without entry → **“Entry time not found”**
* Duplicate exits prevented
* Unknown faces are ignored automatically

---

## 🏗️ Project Structure

```bash
face-attendance-system/
│
├── backend/
│   ├── main.py
│   ├── app/
│   │   ├── face_recognition_utils.py
│   │   ├── known_faces.py
│   │   ├── attendance.py
│
├── data/
│   ├── known_faces/
│   │   ├── Ali/
│   │   │   ├── 1.jpg
│   │   ├── Ahmed/
│   │       ├── 1.jpg
│   ├── attendance.csv
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   ├── style.css
│
└── README.md
```

---

## 🛠️ Tech Stack

| Layer           | Technology                  |
| --------------- | --------------------------- |
| Backend         | FastAPI, Python             |
| Computer Vision | OpenCV, face_recognition    |
| Frontend        | HTML, CSS, JavaScript       |
| Storage         | CSV (can be upgraded to DB) |
| Environment     | Conda                       |

---

## 🧪 Conda Environment Setup

### 1️⃣ Create Conda Environment

```bash
conda create -n face_attendance python=3.10 -y
conda activate face_attendance
```

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn opencv-python face_recognition numpy python-multipart
```

> ⚠️ **Note (Windows Users)**
> You must install **CMake** and **Visual Studio Build Tools** for `face_recognition`.

---

## ▶️ Run the Backend Server

```bash
cd backend
uvicorn main:app --reload
```

Backend will start at:

```
http://127.0.0.1:8000
```

---

## 🌐 Open the Frontend

Simply open:

```bash
frontend/index.html
```

in your browser (Chrome recommended).

---

## 📸 Adding Known Faces

1. Go to:

```bash
data/known_faces/
```

2. Create a folder with the person’s name:

```bash
data/known_faces/Ali/
```

3. Add **clear face images**:

```bash
1.jpg
2.jpg
```

> Use **1–3 high-quality images per person** for best accuracy.

---

## 📊 Attendance CSV Format

```csv
Name,Date,Entry Time,Exit Time,Total Time
Ali,2025-01-10,09:05:00,17:30:00,08:25
```

* One row per user per day
* Total time updates dynamically on every exit

---

## 🔌 API Endpoint

### POST `/recognize`

**Form Data**

* `action`: `entry` | `exit`
* `file`: image file

**Response**

```json
{
  "status": "success",
  "faces": [],
  "messages": ["Exit recorded. Total time 05:30"]
}
```

---

## 🔮 Future Improvements

* 🔐 Authentication & roles
* 🗄️ Database (MongoDB / PostgreSQL)
* 📊 Admin dashboard & reports
* 📷 Live webcam streaming via WebSockets
* 📱 Mobile-friendly UI
* 🧾 Export attendance as PDF / Excel

---

## 👨‍💻 Author

**Muhammad Waqas**
AI & Computer Vision Developer

📬 Open to collaborations & opportunities
🔗 Connect on LinkedIn

---

## ⭐ Support

If you find this project useful:

* ⭐ Star the repository
* 🍴 Fork it
* 💬 Share feedback

