"""src.modules.AppOpenClose

Open/close applications and browser tabs.
"""

from __future__ import annotations

import webbrowser

import pyautogui
from AppOpener import close, open

from src import SpeechToText as STT
from src import TextToSpeech as TTS


def open_apps(query: str) -> None:
	query = (query or "").lower().strip()
	query = query.replace("open", "").replace("launch", "").strip()

	if not query:
		TTS.speak("What should I open?")
		nxt = STT.listen()
		if nxt:
			open_apps(nxt)
		return

	# URLs
	if any(x in query for x in [".com", ".org", ".net", ".co", ".in"]):
		url = query.replace("www.", "").replace(" ", "")
		if not url.startswith("http"):
			url = "https://" + url
		webbrowser.open(url)
		TTS.speak("Opening website")
		return

	# Google / YouTube shortcuts
	if "google" in query:
		TTS.speak("What should I search on Google?")
		q = STT.listen()
		if not q or "nothing" in q or "just open" in q:
			webbrowser.open("https://www.google.com")
			TTS.speak("Opening Google")
		else:
			from src.modules.SearchOnline import search_google

			search_google(q)
		return

	if "youtube" in query:
		TTS.speak("What should I search on YouTube?")
		q = STT.listen()
		if not q or "nothing" in q or "just open" in q:
			webbrowser.open("https://www.youtube.com")
			TTS.speak("Opening YouTube")
		else:
			from src.modules.SearchOnline import search_youtube

			search_youtube(q)
		return

	if "closed tab" in query:
		pyautogui.hotkey("ctrl", "shift", "t")
		TTS.speak("Reopened the last closed tab")
		return

	if "new tab" in query or query == "tab":
		pyautogui.hotkey("ctrl", "t")
		TTS.speak("Opened a new tab")
		return

	# Installed apps
	open(query, match_closest=True)
	TTS.speak(f"Opening {query}")


def closing_apps(query: str) -> None:
	query = (query or "").lower().strip()

	if "tabs" in query:
		TTS.speak("How many tabs should I close?")
		resp = STT.listen() or ""
		n = _parse_number(resp)
		if not n:
			TTS.speak("Okay, I will close one tab.")
			n = 1
		for _ in range(n):
			pyautogui.hotkey("ctrl", "w")
		return

	if "tab" in query:
		pyautogui.hotkey("ctrl", "w")
		TTS.speak("Closed the current tab")
		return

	app = query.replace("close", "").replace("close the", "").strip()
	if not app:
		TTS.speak("Which app should I close?")
		nxt = STT.listen()
		if nxt:
			closing_apps(nxt)
		return

	close(app, match_closest=True)
	TTS.speak(f"Closing {app}")


def _parse_number(text: str) -> int | None:
	text = (text or "").lower()
	mapping = {
		"one": 1,
		"two": 2,
		"three": 3,
		"four": 4,
		"five": 5,
		"six": 6,
		"seven": 7,
		"eight": 8,
		"nine": 9,
		"ten": 10,
	}
	for k, v in mapping.items():
		if k in text:
			return v
	try:
		digits = "".join(ch for ch in text if ch.isdigit())
		return int(digits) if digits else None
	except ValueError:
		return None


