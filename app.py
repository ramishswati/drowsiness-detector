import cv2
import streamlit as st
from mediapipe import Image, ImageFormat
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import os

# Page config
st.set_page_config(
    page_title="Drowsiness Detector",
    page_icon="👁️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #0e1117; }
    h1 { color: #00ccff !important; margin-bottom: 10px !important; }
    .status-box { padding: 25px; border-radius: 20px; text-align: center;
                  font-size: 32px; font-weight: bold; margin: 20px 0; }
    .awake { background-color: #00cc66; color: white; }
    .drowsy { background-color: #ff4b4b; color: white; animation: pulse 0.5s infinite; }
    .no-face { background-color: #444444; color: white; }
    @keyframes pulse { 0% { transform: scale(1); } 50% { transform: scale(1.05); } 100% { transform: scale(1); } }
</style>
""", unsafe_allow_html=True)

# Load model
@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), 'face_landmarker.task')
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.IMAGE,
        num_faces=1
    )
    return vision.FaceLandmarker.create_from_options(options)

# Sidebar settings
with st.sidebar:
    st.title("⚙️ Settings")
    ear_threshold = st.slider("Eye Threshold", 0.1, 0.4, 0.2, 0.01)
    alert_frames = st.slider("Alert after frames", 5, 30, 10)
    camera_idx = st.selectbox("Camera", [0, 1, 2], index=0)
    st.metric("Alert Count", st.session_state.get("alert_count", 0))

# Initialize session state
if 'face_landmarker' not in st.session_state:
    with st.spinner("Loading model..."):
        st.session_state.face_landmarker = load_model()
if 'consecutive_closed' not in st.session_state:
    st.session_state.consecutive_closed = 0
if 'running' not in st.session_state:
    st.session_state.running = False
if 'alert_count' not in st.session_state:
    st.session_state.alert_count = 0

# Buttons
col_title, col_start, col_stop = st.columns([3, 1, 1])
with col_title: st.title("👁️ Drowsiness Detector")
with col_start: start_btn = st.button("▶️ Start", type="primary", use_container_width=True)
with col_stop: stop_btn = st.button("⏹️ Stop", use_container_width=True)

if start_btn: st.session_state.running = True
if stop_btn: st.session_state.running = False; st.session_state.consecutive_closed = 0

status_placeholder = st.empty()

# Detection loop
if st.session_state.running:
    cap = cv2.VideoCapture(camera_idx, cv2.CAP_DSHOW)
    if not cap.isOpened():
        st.error("❌ Camera not found!")
    else:
        st.success("🔴 Detection Running - Close your eyes to test!")
        frame_container = st.empty()

        while st.session_state.running:
            ret, frame = cap.read()
            if not ret: break

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame_mp = Image(image_format=ImageFormat.SRGB, data=frame_rgb)
            results = st.session_state.face_landmarker.detect(frame_mp)

            status, status_class = "😐 No Face", "no-face"
            if results.face_landmarks:
                landmarks = results.face_landmarks[0]

                def calc_ear(idx):
                    p = [landmarks[i] for i in idx]
                    ear = np.linalg.norm([p[1].y - p[3].y, p[2].y - p[4].y]) / (2 * np.linalg.norm([p[0].x - p[5].x, p[0].y - p[5].y]) + 1e-6)
                    return ear

                left_ear = calc_ear([33, 160, 158, 133, 153, 144])
                right_ear = calc_ear([362, 385, 387, 263, 373, 380])
                avg_ear = (left_ear + right_ear) / 2

                if avg_ear < ear_threshold:
                    st.session_state.consecutive_closed += 1
                else:
                    st.session_state.consecutive_closed = 0

                if st.session_state.consecutive_closed > alert_frames:
                    status, status_class = "DROWSY! ALERT!", "drowsy"
                    st.session_state.alert_count += 1
                    st.session_state.consecutive_closed = 0
                else:
                    status, status_class = "AWAKE", "awake"

            cv2.putText(frame, status, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2,
                        (0, 255, 0) if "AWAKE" in status else (0, 0, 255) if "DROWSY" in status else (128, 128, 128), 2)

            frame_container.image(frame, channels="BGR", use_column_width=True)
            status_placeholder.markdown(f'<div class="status-box {status_class}">{status}</div>', unsafe_allow_html=True)

        cap.release()
        st.info("⏹️ Detection stopped")
else:
    st.info("👆 Click **Start** to begin detection")
