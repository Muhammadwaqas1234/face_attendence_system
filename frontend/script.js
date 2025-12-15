const video = document.getElementById("video");
const canvas = document.getElementById("overlay");
const ctx = canvas.getContext("2d");
const statusBox = document.getElementById("status");

const entryBtn = document.getElementById("entryBtn");
const exitBtn = document.getElementById("exitBtn");

const API = "http://127.0.0.1:8000/recognize";
let action = "entry";

/* Clock */
setInterval(() => {
    document.getElementById("clock").innerText =
        new Date().toLocaleTimeString();
}, 1000);

/* Button Toggle */
entryBtn.onclick = () => {
    action = "entry";
    entryBtn.classList.add("active");
    exitBtn.classList.remove("active");
    statusBox.innerText = "ENTRY mode selected";
};

exitBtn.onclick = () => {
    action = "exit";
    exitBtn.classList.add("active");
    entryBtn.classList.remove("active");
    statusBox.innerText = "EXIT mode selected";
};

/* Camera */
navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => video.srcObject = stream);

/* Capture */
function capture() {
    const c = document.createElement("canvas");
    c.width = video.videoWidth;
    c.height = video.videoHeight;
    c.getContext("2d").drawImage(video, 0, 0);
    return new Promise(r => c.toBlob(r, "image/jpeg"));
}

/* Send */
async function processFrame() {
    const blob = await capture();
    if (!blob) return;

    const form = new FormData();
    form.append("action", action);
    form.append("file", blob);

    try {
        const res = await fetch(API, { method: "POST", body: form });
        const data = await res.json();

        draw(data.faces);
        if (data.messages?.length) {
            statusBox.innerText = data.messages.join("\n");
        }
    } catch {
        statusBox.innerText = "Server offline";
    }
}

/* Draw */
function draw(faces) {
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    faces.forEach(f => {
        ctx.strokeStyle = f.name === "Unknown" ? "#ef4444" : "#22c55e";
        ctx.lineWidth = 3;
        ctx.strokeRect(f.box.x, f.box.y, f.box.w, f.box.h);
        ctx.fillStyle = ctx.strokeStyle;
        ctx.fillText(f.name, f.box.x, f.box.y - 6);
    });
}

/* Interval */
setInterval(processFrame, 3000);
