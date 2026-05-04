"""src.modules.SystemControls

Shutdown / restart utilities (Windows).
"""

from __future__ import annotations

import os

from config import SYSTEM_ACTION_DELAY
from src import TextToSpeech as TTS


def shutdown_system() -> None:
	TTS.speak(f"Shutting down in {SYSTEM_ACTION_DELAY} seconds. Please save your work.")
	os.system(f"shutdown /s /t {SYSTEM_ACTION_DELAY}")


def restart_system() -> None:
	TTS.speak(f"Restarting in {SYSTEM_ACTION_DELAY} seconds. Please save your work.")
	os.system(f"shutdown /r /t {SYSTEM_ACTION_DELAY}")


