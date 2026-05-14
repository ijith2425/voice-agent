import pyttsx3

engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 150)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # female voice

engine.say("Hello! This is a test of the voice engine.")
engine.runAndWait()
