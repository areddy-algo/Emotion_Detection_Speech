import streamlit as st
from transformers import Wav2Vec2Processor, Wav2Vec2ForSequenceClassification
import torch
import librosa
import os

# Model name
MODEL_NAME = "Dpngtm/wav2vec2-emotion-recognition"

@st.cache_resource
def load_model():
    processor = Wav2Vec2Processor.from_pretrained(MODEL_NAME)
    model = Wav2Vec2ForSequenceClassification.from_pretrained(MODEL_NAME)
    return processor, model



id2label = {
    0: "Angry",
    1: "Calm",
    2: "Disgust",
    3: "Fearful",
    4: "Happy",
    5: "Neutral",
    6: "Sad",
    7: "Surprised"
}

def predict_emotion(file_path):
    
    processor, model = load_model()
    audio, sr = librosa.load(file_path, sr=None, mono=True)

    if sr != 16000:
        audio = librosa.resample(audio, orig_sr=sr, target_sr=16000)
        sr = 16000

    inputs = processor(audio, sampling_rate=sr, return_tensors="pt", padding=True)

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        pred_id = torch.argmax(probs).item()
        emotion = id2label[pred_id]
        confidence = probs[0][pred_id].item()

    return emotion, confidence

# # ---------------- Streamlit UI ----------------
# st.title("🎵 Speech Emotion Recognition")
# st.write("Upload an audio file (.wav or .mp3) to detect its emotion.")

# # Center the file uploader in a narrow column
# col1, col2, col3 = st.columns([1, 2, 1])

# with col2:
#     uploaded_file = st.file_uploader("", type=["wav", "mp3"], label_visibility="collapsed")

# if uploaded_file is not None:
#     os.makedirs("temp_audio", exist_ok=True)
#     temp_path = os.path.join("temp_audio", uploaded_file.name)

#     if not os.path.exists(temp_path):
#         with open(temp_path, "wb") as f:
#             f.write(uploaded_file.read())

#     st.audio(temp_path)

#     with st.spinner("🔍 Analyzing audio..."):
#         emotion, confidence = predict_emotion(temp_path)

#     st.success(f"✅ Predicted Emotion: **{emotion}**")
#     st.info(f"🎯 Confidence: **{confidence:.2f}**")
