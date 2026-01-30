import os
import re
import shutil
from datetime import datetime

import streamlit as st
from TTS.api import TTS
from pydub import AudioSegment
from pydub.utils import which

# -------------------------
# Force ffmpeg (CRITICAL)
# -------------------------
AudioSegment.converter = which("ffmpeg")

# -------------------------
# Page config
# -------------------------
st.set_page_config(
    page_title="Hindi Horror Story Narrator",
    page_icon="👻",
    layout="centered"
)

# -------------------------
# Horror UI CSS
# -------------------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #0f0f0f, #000000);
    color: #e0e0e0;
}

h1, h2, h3 {
    color: #ff4b4b;
    text-shadow: 0 0 10px rgba(255,75,75,0.4);
}

.stButton>button {
    background: linear-gradient(135deg, #ff4b4b, #7a0000);
    color: white;
    border-radius: 12px;
    padding: 0.6rem 1.2rem;
    font-weight: bold;
    border: none;
}
.stButton>button:hover {
    transform: scale(1.03);
    box-shadow: 0 0 15px rgba(255,75,75,0.6);
}

[data-testid="stFileUploader"] {
    background: #111;
    border: 1px dashed #ff4b4b;
    border-radius: 10px;
    padding: 1rem;
}

audio {
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------
st.markdown("""
<h1 style="text-align:center;">👻 Hindi Horror Story Narrator</h1>
<p style="text-align:center; color:#bbb;">
Offline Horror Voice • XTTS v2 • Best with Headphones 🎧
</p>
<hr>
""", unsafe_allow_html=True)

# -------------------------
# Load TTS model (cached)
# -------------------------
@st.cache_resource
def load_model():
    return TTS(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        gpu=False
    )

tts = load_model()

# -------------------------
# Speaker Upload
# -------------------------
st.subheader("🎙️ Narrator Voice")

uploaded_file = st.file_uploader(
    "Upload clean WAV (10–30 sec, single voice)",
    type=["wav"]
)

SPEAKER_DIR = "speaker"
SPEAKER_WAV = f"{SPEAKER_DIR}/speaker.wav"

if uploaded_file:
    os.makedirs(SPEAKER_DIR, exist_ok=True)
    with open(SPEAKER_WAV, "wb") as f:
        shutil.copyfileobj(uploaded_file, f)
    st.success("✅ Narrator voice saved")

if not os.path.exists(SPEAKER_WAV):
    st.warning("⚠️ Upload narrator voice to continue")
    st.stop()

# -------------------------
# Horror Story Input
# -------------------------
st.subheader("📜 Horror Story")

col1, col2 = st.columns([2, 1])

with col1:
    text = st.text_area(
        "Hindi story",
        height=260,
        placeholder="अंधेरी रात में हवाएँ अचानक थम गईं..."
    )

with col2:
    speed = st.slider(
        "🎚️ Narration Speed",
        0.45, 1.0, 0.65
    )

    add_pauses = st.checkbox(
        "👂 Dramatic pauses",
        value=True
    )

# -------------------------
# Ambience Section
# -------------------------
with st.expander("🌫️ Background Horror Ambience", expanded=True):
    ambience_type = st.selectbox(
        "Ambience type",
        ["None", "Wind", "Whispers", "Drums"]
    )

    ambience_volume = st.slider(
        "Ambience intensity",
        -25, 25, 0
    )

# -------------------------
# Generate Button
# -------------------------
st.markdown("<br>", unsafe_allow_html=True)
generate = st.button("🎧 Generate Horror Narration", use_container_width=True)

# -------------------------
# Utilities
# -------------------------
def preprocess_horror_text(text):
    text = text.strip()
    text = re.sub("।", "। ... ", text)
    text = re.sub(",", ", ", text)
    text = re.sub(r"\s+", " ", text)
    return text



def add_ambience(narration_path, ambience_path, volume_db):
    if not os.path.exists(ambience_path):
        st.error(f"❌ Ambience file missing: {ambience_path}")
        return

    narration = AudioSegment.from_file(narration_path)
    ambience = AudioSegment.from_file(ambience_path)

    narration = narration.set_channels(1).set_frame_rate(22050)
    ambience = ambience.set_channels(1).set_frame_rate(22050)

    ambience = ambience * (len(narration) // len(ambience) + 1)
    ambience = ambience[:len(narration)]
    ambience = ambience + volume_db

    final_audio = narration.overlay(ambience)

    final_audio.export(
        narration_path,
        format="wav",
        parameters=["-ac", "1", "-ar", "22050"]
    )

# -------------------------
# Generate Narration
# -------------------------
if generate:
    if not text.strip():
        st.warning("⚠️ Please write a horror story in Hindi")
    else:
        with st.spinner("Summoning voices from the darkness... 👻"):
            os.makedirs("outputs", exist_ok=True)

            processed_text = preprocess_horror_text(text) if add_pauses else text
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"outputs/horror_story_{timestamp}.wav"

            tts.tts_to_file(
                text=processed_text,
                file_path=output_file,
                language="hi",
                speaker_wav=SPEAKER_WAV,
                speed=speed
            )

            ambience_map = {
                "Wind": "ambience/wind.wav",
                "Whispers": "ambience/whisper.wav",
                "Drums": "ambience/drums.wav"
            }

            if ambience_type != "None":
                add_ambience(
                    narration_path=output_file,
                    ambience_path=ambience_map[ambience_type],
                    volume_db=ambience_volume
                )

        st.success("👻 Horror narration ready")
        st.audio(output_file)

        with st.expander("📁 Output file"):
            st.code(output_file)
