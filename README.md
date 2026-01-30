# 👻 Hindi Horror Story Narrator

A Streamlit-based application that generates spine-chilling horror stories in Hindi using the XTTS v2 model. It features voice cloning, dramatic pacing, and immersive background ambience mixing.

## ✨ Features

- **Voice Cloning**: Upload a clean 10-30 second WAV file to clone any voice.
- **Hindi TTS**: Powered by Coqui TTS (XTTS v2) for high-quality Hindi speech generation.
- **Horror Ambience**: Mix background sounds like Wind, Whispers, or Drums.
- **Dramatic Pacing**: Option to automatically insert dramatic pauses for effect.
- **Customizable**: Adjust narration speed and ambience intensity.

## 🛠️ Prerequisites

- **Python 3.10+**
- **FFmpeg**: Required for audio processing (pydub).

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd tts-converter
   ```

2. **Install dependencies**
   It is recommended to use a virtual environment (e.g., Conda or venv).
   ```bash
   pip install -r requirements.txt
   ```

3. **Install FFmpeg**
   - **Mac (Homebrew)**: `brew install ffmpeg`
   - **Linux (apt)**: `sudo apt install ffmpeg`
   - **Windows**: Download and add to PATH.

## 🚀 Usage

1. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Open in Browser**
   The app will open automatically at `http://localhost:8501`.

3. **Generate Narration**
   - **Upload Voice**: Upload a clean sample of the narrator's voice (WAV format).
   - **Enter Story**: Type or paste your horror story in Hindi.
   - **Settings**: Adjust speed and select background ambience.
   - **Generate**: Click "Generate Horror Narration" and wait for the magic.

## 📂 Project Structure

- `app.py`: Main application logic.
- `ambience/`: Contains background sound effects (wind, drums, whispers).
- `speaker/`: Stores the uploaded speaker reference audio.
- `outputs/`: Generated audio files are saved here.
- `requirements.txt`: Python dependencies.

## ⚠️ Notes

- The first run will download the XTTS v2 model, which may take some time.
- The application is currently configured to run on CPU (`gpu=False`). To enable GPU, modify `app.py`:
  ```python
  return TTS(
      model_name="tts_models/multilingual/multi-dataset/xtts_v2",
      gpu=True  # Change to True
  )
  ```
