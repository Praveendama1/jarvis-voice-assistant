# Jarvis Voice Assistant

A compilation of Python voice assistant scripts representing different stages of development.

## Files Included

1. **`jarvis_gui.py`**: A simple voice assistant script utilizing Google Speech Recognition and `pyttsx3` text-to-speech engine to listen to basic commands like checking the time or opening Google.
2. **`jarvis_speech.py`**: An updated version of the voice assistant with improved speech recognition timeout settings and error handling.
3. **`whisper_jarvis.py`**: A modern AI voice assistant that leverages OpenAI's Whisper model (`whisper-1`) for precise voice transcription, and `gpt-4o-mini` for intelligent replies.

## Installation & Setup

Install the required Python dependencies:
```bash
pip install speechrecognition pyttsx3 openai requests
```

For Whisper integration in `whisper_jarvis.py`, configure your OpenAI API Key inside the script:
```python
OPENAI_API_KEY = "your-api-key-here"
```
