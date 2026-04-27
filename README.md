<div align="center">

# 😴 Drowsiness Detector
### Real-Time Driver Safety System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.13-green?style=for-the-badge&logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.33-orange?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**An AI-powered real-time drowsiness detection system that monitors eye activity via webcam and triggers an instant alarm when driver fatigue is detected — potentially saving lives on the road.**

</div>

---

## 🎬 Demo

| Status | Preview |
|--------|---------|
| 🟢 **AWAKE** | Eyes open — EAR above threshold — System monitoring |
| 🔴 **DROWSY** | Eyes closed too long — ALARM triggered immediately |
| ⚫ **No Face** | No face detected in frame |

---

## ✨ Key Features

- 👁️ **Real-time Eye Tracking** — MediaPipe detects 468 facial landmarks per frame
- 📐 **EAR Algorithm** — Eye Aspect Ratio formula for precise drowsiness measurement
- 🔔 **Instant Alarm** — PyGame triggers audio alert before it's too late
- 🎛️ **Adjustable Sensitivity** — Custom threshold & alert frame settings
- 🌐 **Web-based UI** — Clean Streamlit interface, no installation hassle
- ⚡ **Lightweight & Fast** — Runs smoothly on standard hardware

---

## 🧠 How It Works

```
📷 Camera Feed (OpenCV)
        │
        ▼
🔍 Face Detection (MediaPipe — 468 landmarks)
        │
        ▼
👁️ Extract Eye Points (6 points per eye)
        │
        ▼
📐 Calculate EAR = Vertical Distance / Horizontal Distance
        │
        ▼
⚠️  EAR < 0.20 → Consecutive Frame Counter++
        │
        ▼
🚨 Counter > 10 Frames → DROWSY ALARM TRIGGERED!
```

---

## 🛠️ Tech Stack

| Library | Purpose | Version |
|---------|---------|---------|
| **OpenCV** | Camera capture & image processing | 4.13.0 |
| **MediaPipe** | Face landmark detection (Google) | 0.10.33 |
| **Streamlit** | Interactive web UI | 1.32+ |
| **NumPy** | Mathematical calculations (EAR) | 2.4.4 |
| **PyGame** | Audio alarm playback | 2.6.1 |
| **SciPy** | Scientific computations | 1.17.1 |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Webcam

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/ramishswati/drowsiness-detector.git
cd drowsiness-detector

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
source venv/Scripts/activate    # Windows
source venv/bin/activate        # Mac/Linux

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the application
streamlit run app.py
```

### 🌐 Open in Browser
```
http://localhost:8501
```

---

## 🎛️ Configuration

| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| Eye Threshold | `0.20` | 0.1 – 0.4 | Lower = more sensitive |
| Alert Frames | `10` | 5 – 30 | Frames before alarm fires |
| Camera Index | `0` | 0, 1, 2 | Select webcam device |

---

## 📁 Project Structure

```
drowsiness-detector/
│
├── 📄 app.py                   # Main Streamlit application
├── 🤖 face_landmarker.task     # MediaPipe pre-trained model
├── 📋 requirements.txt         # Python dependencies
└── 🚫 .gitignore               # Git ignore rules
```

---

## 📐 EAR Formula

```
        |p2-p6| + |p3-p5|
EAR =  ───────────────────
            2 × |p1-p4|

p1, p4 = Horizontal eye points
p2, p3, p5, p6 = Vertical eye points

EAR ≈ 0.3  →  Eyes Open   ✅
EAR < 0.2  →  Eyes Closed ⚠️
```

---

## 🔮 Future Improvements

- [ ] 📱 Mobile app version
- [ ] 📊 Drowsiness history & analytics dashboard
- [ ] 🎙️ Voice alert system
- [ ] 🌙 Night vision / low light support
- [ ] 📧 Email/SMS alert to emergency contact

---

## 👨‍💻 Author

<div align="center">

**Ramish Khan**  
*AI Engineer | Python Developer*

[![GitHub](https://img.shields.io/badge/GitHub-ramishswati-black?style=flat-square&logo=github)](https://github.com/ramishswati)
[![Email](https://img.shields.io/badge/Email-kramish033@gmail.com-red?style=flat-square&logo=gmail)](mailto:kramish033@gmail.com)

</div>

---

<div align="center">

⭐ **If this project helped you, please give it a star!** ⭐

*Built with ❤️ for road safety*

</div>
