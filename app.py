import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

st.set_page_config(page_title="Movie Drama Translator", layout="wide")

st.title("🎬 Movie & Drama Translator + Voice")
st.write("Paste any movie/drama dialogues and listen them translated in Hindi/Urdu/English.")

# Input text
text = st.text_area("Paste Movie/Drama Dialogues (Any Language)")

# Select target language
target_lang = st.selectbox("Select Target Language", ["ur", "hi", "en"])

if st.button("Translate & Speak"):
    if text.strip():
        # Translate text
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
        st.subheader("🌐 Translated Text")
        st.write(translated)

        # Convert to speech
        tts = gTTS(translated, lang=target_lang)
        audio_file = "output.mp3"
        tts.save(audio_file)

        st.audio(audio_file, format="audio/mp3")
        st.success("✅ Audio generated successfully!")
    else:
        st.warning("⚠️ Please paste some dialogues first!")
