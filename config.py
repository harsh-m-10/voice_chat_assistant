# Configuration file for Voice Chat Assistant

# Ollama Configuration
OLLAMA_API_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL_NAME = "jarvis"

# Speech Recognition Configuration
VOSK_MODEL_PATH = "vosk-model-en-us-0.22-lgraph"
SAMPLE_RATE = 16000
AUDIO_TIMEOUT = 10  # seconds

# Text-to-Speech Configuration
TTS_RATE = 180  # words per minute
TTS_VOLUME = 1.0  # 0.0 to 1.0

# Audio Recording Configuration
AUDIO_THRESHOLD = 100
SILENCE_DURATION = 1.0  # seconds
MAX_RECORDING_DURATION = 10  # seconds

# File Paths
HISTORY_FILE = "data/history.json"

# Streamlit Configuration
STREAMLIT_PAGE_TITLE = "Jarvis Assistant"
STREAMLIT_PAGE_ICON = "🎙️"
STREAMLIT_LAYOUT = "wide"
