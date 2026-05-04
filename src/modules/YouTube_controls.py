"""src.modules.YouTube_controls

Voice-controlled YouTube hotkeys.

Note: This module sends keyboard shortcuts to the active window.
"""

from __future__ import annotations

import keyboard
import pyautogui

from src import SpeechToText as STT
from src import TextToSpeech as TTS


def youtube_controls() -> None:
	TTS.speak("YouTube controls enabled. Say 'disable controls' to stop.")
	while True:
		cmd = STT.listen()
		if not cmd:
			continue
		cmd = cmd.lower()

		if ("disable" in cmd or "stop" in cmd or "close" in cmd) and "control" in cmd:
			TTS.speak("YouTube controls disabled.")
			return

		if "pause" in cmd or "play" in cmd:
			pyautogui.press("k")
		elif "mute" in cmd:
			pyautogui.press("m")
		elif "full screen" in cmd or "fullscreen" in cmd:
			pyautogui.press("f")
		elif "theatre" in cmd or "theater" in cmd:
			pyautogui.press("t")
		elif "rewind" in cmd:
			pyautogui.press("j")
		elif "forward" in cmd:
			pyautogui.press("l")
		elif "caption" in cmd or "subtitle" in cmd:
			pyautogui.press("c")
		elif "next chapter" in cmd:
			keyboard.press_and_release("ctrl+right")
		elif "previous chapter" in cmd:
			keyboard.press_and_release("ctrl+left")
		elif "next" in cmd:
			pyautogui.hotkey("shift", "n")
		elif "previous" in cmd:
			pyautogui.hotkey("shift", "p")


