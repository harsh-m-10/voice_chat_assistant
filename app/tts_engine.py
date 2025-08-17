# app/tts_engine.py

import pyttsx3
import threading

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 180)
        self.engine.setProperty("volume", 1.0)
        self.lock = threading.Lock()

    def speak_streaming(self, tokens: list[str]):
        def _run():
            with self.lock:
                for token in tokens:
                    self.engine.say(token)
                self.engine.runAndWait()

        threading.Thread(target=_run, daemon=True).start()

    def speak(self, text: str):
        def _run():
            with self.lock:
                self.engine.say(text)
                self.engine.runAndWait()

        threading.Thread(target=_run, daemon=True).start()
