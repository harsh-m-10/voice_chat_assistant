# Voice Chat Assistant

A local voice AI assistant built with Python that provides real-time speech-to-text, AI conversation, and text-to-speech capabilities. The assistant runs entirely on your local machine using Ollama for the language model and Vosk for speech recognition.

## Features

- Real-time speech recognition using Vosk
- Local AI conversation powered by Ollama
- Text-to-speech output with pyttsx3
- Web-based interface built with Streamlit
- Persistent chat history
- Fully offline speech recognition
- Streaming AI responses

## Prerequisites

- Python 3.8 or higher
- Ollama installed and running locally
- Microphone and speakers/headphones
- Windows 10/11 (tested on Windows)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/harsh-m-10/voice_chat_assistant.git
cd voice_chat_assistant
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Install Ollama and create the Jarvis model:
```bash
# Install Ollama from https://ollama.ai/
# Then create the model:
ollama create jarvis -f Modelfile
```

## Usage

1. Start Ollama and ensure the Jarvis model is available:
```bash
ollama serve
```

2. Run the application:
```bash
python main.py
```

3. The Streamlit interface will open in your browser. Click "Talk to Jarvis" to start a voice conversation.

## Project Structure

```
voice_chat_assistant/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── Modelfile              # Ollama model configuration
├── app/                   # Core application modules
│   ├── tts_engine.py      # Text-to-speech functionality
│   ├── stt_engine.py      # Speech-to-text functionality
│   ├── llm_engine.py      # LLM integration
│   ├── chat_manager.py    # Conversation management
│   └── audio_utils.py     # Audio utilities
├── ui/                    # User interface
│   └── streamlit_app.py   # Streamlit web app
├── data/                  # Data storage
│   └── history.json       # Chat history
└── vosk-model-en-us-0.22-lgraph/  # Speech recognition model
```

## Configuration

### Speech Recognition
The project uses the Vosk English model included in the repository. For other languages, download models from [Vosk Models](https://alphacephei.com/vosk/models) and update the model path in `app/stt_engine.py`.

### Text-to-Speech
Modify speech settings in `app/tts_engine.py`:
- Speech rate (default: 180 WPM)
- Volume (default: 1.0)
- Voice selection

### AI Model
The assistant uses a custom Ollama model based on Gemma 3:1B. You can modify the model by editing the `Modelfile` and recreating the model.

## Troubleshooting

### Audio Issues
- Ensure your microphone is properly connected and set as default
- Check that PyAudio is installed correctly for your platform
- On Windows, the project includes PyAudio in requirements.txt

### Ollama Connection
- Make sure Ollama is running: `ollama serve`
- Verify the Jarvis model exists: `ollama list`
- Check that port 11434 is available

### Speech Recognition
- The Vosk model requires approximately 1GB of disk space
- Ensure the model directory is present in the project root

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- [Vosk](https://alphacephei.com/vosk/) for offline speech recognition
- [Ollama](https://ollama.ai/) for local LLM inference
- [Streamlit](https://streamlit.io/) for the web interface
- [pyttsx3](https://pypi.org/project/pyttsx3/) for text-to-speech
