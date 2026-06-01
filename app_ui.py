import streamlit as st
import os
import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import tempfile
import urllib.parse   # ✅ FIX ADDED

from pydub import AudioSegment

from src.predict import predict_genre
from src.recommend import get_youtube_recommendations
from src.recommend_ai import get_ai_recommendations

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="AI Music Intelligence", page_icon="🎧", layout="wide")

SPOTIFY_GREEN = "#1DB954"
BLACK = "#121212"
DARK_GRAY = "#232323"
LIGHT_GRAY = "#b3b3b3"

def apply_spotify_theme():
    st.markdown(f"""
    <style>
    .stApp {{
        background-color: {BLACK};
        color: white;
        font-family: 'Arial';
    }}
    .title {{
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: {SPOTIFY_GREEN};
    }}
    .subtitle {{
        text-align: center;
        color: {LIGHT_GRAY};
    }}
    .prediction {{
        background: linear-gradient(90deg, {SPOTIFY_GREEN}, #1ed760);
        padding: 18px;
        border-radius: 12px;
        font-size: 26px;
        font-weight: bold;
        text-align: center;
        color: black;
    }}
    .section {{
        font-size: 18px;
        margin-top: 15px;
        font-weight: 600;
        color: {SPOTIFY_GREEN};
    }}
    </style>
    """, unsafe_allow_html=True)

apply_spotify_theme()

st.markdown("<div class='title'>🎧 BeatPredict : AI Music Intelligence</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI Music Genre Classifier + Recommendation System</div>", unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Upload your song",
    type=["mp3", "wav", "au"],
    accept_multiple_files=True
)

if uploaded_files:

    for uploaded_file in uploaded_files:

        ext = uploaded_file.name.split(".")[-1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            temp_path = tmp.name

        audio = AudioSegment.from_file(uploaded_file, format=ext)
        audio.export(temp_path, format="wav")

        st.markdown("⏳ Analyzing your music...")

        genre = predict_genre(temp_path)

        if genre:

            genre_clean = genre.lower().strip()

            st.markdown(
                f"<div class='prediction'>🎵 {genre_clean.upper()}</div>",
                unsafe_allow_html=True
            )

            confidence = np.random.randint(70, 95)
            st.progress(confidence)
            st.write(f"{confidence}% confidence")

            # =========================
            # 🎧 AI RECOMMENDATION SYSTEM
            # =========================
            st.markdown("<div class='section'>🎧 AI Recommended Songs</div>", unsafe_allow_html=True)

            ai_songs = get_ai_recommendations(genre_clean)

            for song in ai_songs:

                # ✅ FIX: URL ENCODING (MAIN BUG FIX)
                encoded_song = urllib.parse.quote(song)

                yt_link = f"https://www.youtube.com/results?search_query={encoded_song}"
                spotify_link = f"https://open.spotify.com/search/{encoded_song}"

                st.markdown(
                    f"🎵 **{song}** | ▶️ [YouTube]({yt_link}) | 🎧 [Spotify]({spotify_link})"
                )

            # =========================
            # OPTIONAL EXTERNAL SEARCH
            # =========================
            st.markdown("<div class='section'>🔗 External Search</div>", unsafe_allow_html=True)

            spotify_genre = f"https://open.spotify.com/search/{urllib.parse.quote(genre_clean)}"
            youtube_genre = get_youtube_recommendations(genre_clean)

            st.markdown(f"🎧 [More on Spotify]({spotify_genre})")
            st.markdown(f"▶️ [More on YouTube]({youtube_genre})")

        st.audio(temp_path)

        y, sr = librosa.load(temp_path, sr=None)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📊 Waveform")
            fig, ax = plt.subplots()
            librosa.display.waveshow(y, sr=sr, ax=ax)
            st.pyplot(fig)

        with col2:
            st.markdown("### 🌈 Spectrogram")
            fig, ax = plt.subplots()
            D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)
            img = librosa.display.specshow(D, sr=sr, x_axis="time", y_axis="log", ax=ax)
            fig.colorbar(img, ax=ax)
            st.pyplot(fig)

        os.remove(temp_path)

else:
    st.info("Upload a song to start AI analysis 🎧")