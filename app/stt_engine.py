# app/stt_engine.py

import os
import queue
import sounddevice as sd
import vosk
import json
import time

class SpeechToText:
    def __init__(self, model_path=None):
        if model_path is None:
            base_dir = os.path.dirname(os.path.dirname(__file__))  # Go from /app/ to project root
            model_path = os.path.join(base_dir, "vosk-model-en-us-0.22-lgraph")

        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Vosk model not found at: {model_path}")

        self.model = vosk.Model(model_path)
        self.q = queue.Queue()
        self.samplerate = 16000
        self.device = None

    def _callback(self, indata, frames, time, status):
        if status:
            print(status)
        self.q.put(bytes(indata))

    def listen_live(self, ui_callback=None, timeout=10) -> str:
        with sd.RawInputStream(samplerate=self.samplerate, blocksize=8000,
                               device=self.device, dtype='int16',
                               channels=1, callback=self._callback):
            rec = vosk.KaldiRecognizer(self.model, self.samplerate)
            rec.SetWords(True)
            result_text = ""
            collected = []
            start_time = time.time()

            while time.time() - start_time < timeout:
                if not self.q.empty():
                    data = self.q.get()
                    if rec.AcceptWaveform(data):
                        result = json.loads(rec.Result())
                        text = result.get("text", "")
                        collected.append(text)
                        if ui_callback:
                            ui_callback(" ".join(collected))
                    else:
                        partial = json.loads(rec.PartialResult())
                        if ui_callback:
                            ui_callback(" ".join(collected) + " " + partial.get("partial", ""))
            final = json.loads(rec.FinalResult())
            collected.append(final.get("text", ""))
            return " ".join(collected).strip()
