# AI Voice Assistant (Python)

Voice-controlled desktop assistant built with Python.

## Highlights

- Configurable assistant name (Jarvis/Friday/anything) via `config.py`
- Speech-to-Text: `SpeechRecognition`
- Text-to-Speech: `pyttsx3`
- Open/close apps (AppOpener)
- Google / YouTube / Wikipedia search
- WhatsApp messaging (pywhatkit)
- YouTube keyboard controls

## Privacy (Important)

This repository is **safe to publish**:

- No phone numbers or personal contacts are stored in code.
- Your real contacts file should be placed at `resources/contacts.csv`.
- `resources/contacts.csv` is ignored by git (see `.gitignore`).
- An example file is provided: `resources/contacts.example.csv`.

## Quick Start

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Change Assistant Name

Edit `config.py`:

```python
ASSISTANT_NAME = "Jarvis"
```

## WhatsApp Setup

1. Copy example contacts:
   - from: `resources/contacts.example.csv`
   - to:   `resources/contacts.csv`

2. Put your real contacts in `resources/contacts.csv` (it will stay local).

CSV format:

```csv
Name,Phone Number
Mom,9999999999
Best Friend,8888888888
```

## Notes

- Microphone input may require **PyAudio**. Installation differs per OS.
- This project targets Windows shortcuts for system shutdown/restart.

## License

MIT

