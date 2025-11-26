const express = require('express');
const cors = require('cors');
const multer = require('multer');
const fs = require('fs');

const app = express();
const PORT = 5000;

/* ======================
   MIDDLEWARE
====================== */

app.use(cors());
app.use(express.json());

/* ======================
   FILE UPLOAD (AUDIO)
====================== */

const upload = multer({ dest: "uploads/" });

if (!fs.existsSync("uploads")) {
  fs.mkdirSync("uploads");
}

/* ======================
   HEALTH CHECK
====================== */

app.get("/", (req, res) => {
  res.send("ASHA Backend Running ✅");
});

/* ======================
   DASHBOARD STATS
====================== */

app.get("/api/stats", (req, res) => {
  res.json({
    patients: 120,
    vaccinations: 85,
    pending: 14
  });
});

/* ======================
   WEEKLY ANALYTICS
====================== */

app.get("/api/weekly", (req, res) => {
  res.json([
    { day: "Mon", patients: 40, vaccinations: 10 },
    { day: "Tue", patients: 60, vaccinations: 15 },
    { day: "Wed", patients: 80, vaccinations: 40 },
    { day: "Thu", patients: 90, vaccinations: 50 },
    { day: "Fri", patients: 100, vaccinations: 65 },
    { day: "Sat", patients: 110, vaccinations: 75 },
    { day: "Sun", patients: 120, vaccinations: 85 }
  ]);
});

/* ======================
   PATIENT LIST
====================== */

app.get("/api/patients", (req, res) => {
  res.json([
    { id: 1, name: "Ravi Kumar", age: 34, status: "Healthy" },
    { id: 2, name: "Meena Devi", age: 52, status: "Observation" },
    { id: 3, name: "Amit Singh", age: 40, status: "Needs Follow-up" }
  ]);
});

/* ======================
   APPOINTMENTS
====================== */

app.get("/api/appointments", (req, res) => {
  res.json([
    { name: "Ravi Kumar", time: "Today 4PM" },
    { name: "Meena Devi", time: "Tomorrow 10AM" },
    { name: "Amit Singh", time: "Friday 11AM" }
  ]);
});

/* ======================
   AUDIO TRIAGE UPLOAD
====================== */

app.post("/api/triage/audio", upload.single("audio"), (req, res) => {
  console.log("✅ Audio Received:", req.file.filename);
  
  // Simulated analysis
  res.json({
    risk: "Green",
    confidence: "92%",
    message: "No alarming respiratory symptoms detected"
  });
});

/* ======================
   SERVER START
====================== */

app.listen(PORT, () => {
  console.log(`✅ Backend running on http://localhost:${PORT}`);
});
