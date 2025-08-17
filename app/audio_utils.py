# app/audio_utils.py

import sounddevice as sd
import numpy as np
import queue
import threading

class AudioRecorder:
    def __init__(self, samplerate=16000, threshold=100, silence_duration=1.0):
        self.samplerate = samplerate
        self.threshold = threshold
        self.silence_duration = silence_duration
        self.q = queue.Queue()
        self.recording = []
        self._stop = threading.Event()

    def _audio_callback(self, indata, frames, time, status):
        volume_norm = np.linalg.norm(indata) * 10
        if volume_norm > self.threshold:
            self.q.put(indata.copy())

    def record_until_silence(self, max_duration=10):
        self._stop.clear()
        self.recording.clear()

        with sd.InputStream(callback=self._audio_callback,
                            channels=1,
                            samplerate=self.samplerate):
            silence_counter = 0
            frame_duration = 0.1
            for _ in range(int(max_duration / frame_duration)):
                try:
                    data = self.q.get(timeout=frame_duration)
                    self.recording.append(data)
                    silence_counter = 0
                except queue.Empty:
                    silence_counter += frame_duration
                    if silence_counter >= self.silence_duration:
                        break

        return np.concatenate(self.recording, axis=0)
