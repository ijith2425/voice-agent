import streamlit as st
from src.helper import voice_input, text_to_speech, llm_model_object

def main():
    st.title("🎙️ Multilingual AI Assistant")

    if st.button("Ask me anything!"):
        with st.spinner("Listening..."):
            # Capture voice input
            text = voice_input()

            if text:  # Only proceed if some text was recognized
                # Generate response from Gemini
                response = llm_model_object(text)

                # Convert response to speech
                text_to_speech(response)

                # Display audio player and download link
                with open("speech.mp3", 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                
                st.text_area(label="Response:", value=response, height=350)
                st.audio(audio_bytes, format='audio/mp3')
                st.download_button(
                    label="Download Speech",
                    data=audio_bytes,
                    file_name="speech.mp3",
                    mime="audio/mp3"
                )
            else:
                st.warning("No speech was detected. Please try again.")

if __name__ == "__main__":
    main()


