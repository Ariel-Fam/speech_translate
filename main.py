import speech_recognition as sr
from googletrans import Translator
import playsound
import streamlit as st
from gtts import gTTS
import os
import time


class SpeechTranslate:

    translation_list = []

    def __init__(self):

        self.translator = Translator()
        self.recognizer = sr.Recognizer()

    def extract_text(self):
        while True:
            try:
                with sr.Microphone() as source:

                    self.recognizer.adjust_for_ambient_noise(source, duration=7)

                    st.write("<h4 style='text-align: center;color:yellow;'>Speak Now...</h4>", unsafe_allow_html=True)

                    self.audio = self.recognizer.listen(source, phrase_time_limit=180, timeout=40)

                    st.write("<h4 style='text-align: center;color:pink;'>Extracting Text</h4>", unsafe_allow_html=True)

                    self.text = self.recognizer.recognize_google(self.audio, language='en')
                    self.translation_list.append(self.text)
                return self.text
            except sr.UnknownValueError:
                self.recognizer = sr.Recognizer()
                continue

    def translate_text(self, text):

        self.french_text = self.translator.translate(text, dest="fr")

        return self.french_text.text

    def text_to_speech(self, french_text):

        self.tts = gTTS(french_text, lang="fr")

        self.mp3 = "french_audio.mp3"

        self.tts.save(self.mp3)

        try:
            with open(self.mp3, "rb") as audio_file:
                audio_bytes = audio_file.read()
                st.audio(audio_bytes, format="audio/mp3")
                st.image("images/Space Pointer Logo.png")
        except Exception as e:
            print(f"Error while playing audio: {e}")
        finally:
            if os.path.exists(self.mp3):
                os.remove(self.mp3)
                print("Removed mp3 file")


    def main(self):

        st.set_page_config(layout="wide",
                           page_icon="favicon.ico",
                           page_title="Speech Tranlsate")

        st.subheader("Speech to Translation and Audio Playback")
        translator = SpeechTranslate()
        if st.button("Speak and Translate", icon=f"️🎤"):
            with st.spinner("Loading"):
                text = translator.extract_text()
                st.write("Original Text:", text)
                french_text = translator.translate_text(text)
                st.write("Translated Text (French):", french_text)
                translator.text_to_speech(french_text)
                st.write(translator.translation_list)


if __name__ == "__main__":
    translate = SpeechTranslate()
    translate.main()



