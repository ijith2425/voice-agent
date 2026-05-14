import os
import logging
import speech_recognition as sr
import google.generativeai as genai
from gtts import gTTS

logger = logging.getLogger(__name__)

# Prefer environment variable for API key. If not set, fall back to the existing value
# (kept for backward compatibility) but log a warning so the user can move the key
# into a secure place.
GOOGLE_API_KEY = os.getenv(
    "GOOGLE_API_KEY",
    "AIzaSyBDPJXi3djmtSz-sFqZ-slBThPBv4rutmM"
)

if not os.getenv("GOOGLE_API_KEY"):
    logger.warning("Using embedded GOOGLE_API_KEY; consider setting the GOOGLE_API_KEY environment variable for security.")

try:
    # Configure the Generative AI library
    genai.configure(api_key=GOOGLE_API_KEY)
except Exception as e:
    # Don't raise here — allow the rest of the app to start and return helpful errors
    logger.exception("Failed to configure generative AI client: %s", e)


def voice_input(timeout: float = None):
    """Capture voice input from the microphone and return as text.

    Returns:
        str | None: recognized text or None if recognition failed.
    """
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source, timeout=timeout)
    except Exception as e:
        logger.exception("Microphone input failed: %s", e)
        return None

    try:
        text = r.recognize_google(audio)  # Using Google Speech Recognition
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        logger.info("Speech not understood by speech recognizer")
        return None
    except sr.RequestError as e:
        logger.exception("Could not request results from speech recognition service: %s", e)
        return None


def text_to_speech(text: str, filename: str = "speech.mp3") -> bool:
    """Convert text to speech and save as MP3.

    Returns True on success, False on failure.
    """
    if not text:
        logger.warning("text_to_speech called with empty text")
        return False

    try:
        tts = gTTS(text=text, lang="en")
        tts.save(filename)
        return True
    except Exception as e:
        logger.exception("Failed to synthesize speech: %s", e)
        return False


def llm_model_object(user_text: str) -> str:
    """Generate a medium-length response from the Gemini model.

    If the generative model fails, returns a helpful fallback message.
    """
    if not user_text:
        return "I didn't receive any input to generate a response."

    try:
        # Keep the existing call but guard it so failures don't crash the app.
        model = genai.GenerativeModel("gemini-2.5-flash-lite")
        response = model.generate_content(user_text)

        # Ensure we return a plain string and keep a reasonable length
        text = getattr(response, "text", None) or str(response)
        medium_response = text[:1500]
        return medium_response
    except Exception as e:
        logger.exception("LLM generation failed: %s", e)
        return "Sorry — I'm having trouble contacting the language model right now. Please try again later."
