# dashboard.py
import os
import streamlit as st
from emotion_detection import predict_emotion  # Import your function

# Folder containing available audio files
AUDIO_DIR = "temp_audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

def _clear_state():
    for k in ["selected_audio_path", "analysis_result"]:
        st.session_state[k] = None

def demo_dashboard(_gettext=None):
    
    st.write("Select a speech audio file from the dropdown and analyze it.")

    # Initialize session state
    st.session_state.setdefault("selected_audio_path", None)
    st.session_state.setdefault("analysis_result", None)

    # List available audio files
    audio_files = [f for f in os.listdir(AUDIO_DIR) if f.lower().endswith((".wav", ".mp3"))]

    if not audio_files:
        st.warning("⚠️ No audio files found in the 'temp_audio' directory.")
        return

    # Select audio file from dropdown
    selected_file = st.selectbox("🎵 Choose an audio file:", audio_files)

    if selected_file:
        st.session_state.selected_audio_path = os.path.join(AUDIO_DIR, selected_file)
        st.session_state.analysis_result = None

    # Buttons
    col1, col2 = st.columns([1, 1])
    with col1:
        run = st.button("Run Analysis", disabled=not st.session_state.selected_audio_path)
    with col2:
        clear = st.button("Clear")

    if clear:
        _clear_state()
        st.rerun()

    if run and st.session_state.selected_audio_path:
        with st.spinner("🔍 Processing audio..."):
            try:
                # predict_emotion returns (emotion, confidence)
                emotion, confidence = predict_emotion(st.session_state.selected_audio_path)
                st.session_state.analysis_result = (emotion, confidence)
            except Exception as e:
                st.error(f"❌ Error processing file: {e}")

    # Show results in 2 columns side by side
    if st.session_state.selected_audio_path and st.session_state.analysis_result:
        left, right = st.columns([1, 1])

        with left:
            st.subheader("🎵 Selected Audio")
            st.audio(st.session_state.selected_audio_path)

        with right:
            st.subheader("✅ Analysis Result")
            emotion, confidence = st.session_state.analysis_result
            st.markdown(f"**Predicted Emotion:** {emotion}")
            



