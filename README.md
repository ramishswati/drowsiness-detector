# 😴 Drowsiness Detector

A real-time AI-powered drowsiness detection system that monitors eye activity through a webcam and triggers an alarm when drowsiness is detected. Built with Python, MediaPipe, OpenCV, and Streamlit.

---

## 🎯 Features

- 👁️ Real-time eye tracking using MediaPipe Face Landmarks (468 points)
- 📊 Eye Aspect Ratio (EAR) algorithm for drowsiness detection
- 🔔 Instant alarm system using PyGame when drowsiness is detected
- 🎛️ Adjustable sensitivity settings (threshold & alert frames)
- 🌐 Clean web-based UI built with Streamlit
- 🟢 Live status indicator (AWAKE / DROWSY)

---

## 🛠️ Tech Stack

| Library | Purpose | Version |
|---|---|---|
| OpenCV | Camera access & image processing | 4.13.0 |
| MediaPipe | Face landmark detection | 0.10.33 |
| Streamlit | Web UI | 1.32+ |
| NumPy | EAR formula calculations | 2.4.4 |
| PyGame | Alarm sound playback | 2.6.1 |
| SciPy | Scientific calculations | 1.17.1 |

---

## 🧠 How It Works

```
Camera (OpenCV)
      ↓
Face Detection (MediaPipe - 468 landmarks)
      ↓
Eye Points Extract (6 points per eye)
      ↓
EAR = (vertical distance) / (horizontal distance)
      ↓
EAR < Threshold → Count Frames
      ↓
Frames > Alert Limit → 🔴 ALARM!
```

---

## 🚀 Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/ramishswati/drowsiness-detector.git
cd drowsiness-detector
```

**2. Create virtual environment**
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the app**
```bash
streamlit run app.py
```

---

## 🎛️ Settings

| Setting | Default | Description |
|---|---|---|
| Eye Threshold | 0.20 | Lower = more sensitive |
| Alert Frames | 10 | Frames before alarm triggers |
| Camera | 0 | Camera device index |

---

## 📁 Project Structure

```
drowsiness-detector/
├── app.py                  # Main application
├── face_landmarker.task    # MediaPipe pre-trained model
├── requirements.txt        # Dependencies
└── .gitignore
```

---

## 👨‍💻 Author

**Ramish Khan** — AI Engineer  
📧 kramish033@gmail.com  
🐙 [github.com/ramishswati](https://github.com/ramishswati)

---

⭐ If you found this useful, please give it a star!
