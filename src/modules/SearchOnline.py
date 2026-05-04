"""src.modules.SearchOnline

Search helpers for Google / YouTube / Wikipedia.
"""

from __future__ import annotations

import webbrowser

import pywhatkit
import wikipedia
from requests import get

from src import SpeechToText as STT
from src import TextToSpeech as TTS


def _clean_query(query: str, remove_words: list[str]) -> str:
	q = (query or "").lower()
	for w in remove_words:
		q = q.replace(w, "")
	return " ".join(q.split()).strip()


def search_google(query: str) -> None:
	q = _clean_query(
		query,
		[
			"open google and search",
			"search about",
			"search",
			" on google",
			"google",
			"find about",
			"find",
		],
	)
	if not q:
		TTS.speak("What should I search on Google?")
		q = STT.listen() or ""

	q = q.strip()
	if not q:
		return

	TTS.speak("Here is what I found.")
	try:
		pywhatkit.search(q)
		try:
			summary = wikipedia.summary(q, sentences=1)
			TTS.speak(summary)
		except Exception:
			# Wikipedia may not have a summary for everything.
			pass
	except Exception:
		TTS.speak("Sorry, I couldn't search right now.")


def search_youtube(query: str) -> None:
	q = _clean_query(
		query,
		[
			"search about",
			"search",
			"find",
			"from youtube",
			"on youtube",
		],
	)

	q = q.replace("play", "").strip()
	if not q:
		TTS.speak("What should I search on YouTube?")
		q = (STT.listen() or "").strip()
	if not q:
		return

	web = "https://www.youtube.com/results?search_query=" + q.replace(" ", "+")
	webbrowser.open(web)

	# Ask to autoplay best result
	TTS.speak("Should I play the top result?")
	conf = (STT.listen() or "").lower()
	if any(w in conf for w in ["no", "nope", "don't", "do not"]):
		TTS.speak("Okay.")
		return
	try:
		pywhatkit.playonyt(q)
		TTS.speak("Playing.")
	except Exception:
		TTS.speak("Sorry, I couldn't play that right now.")


def search_wikipedia(query: str) -> None:
	q = _clean_query(query, ["on wikipedia", "search about", "search", "find", "wikipedia"])
	if not q:
		TTS.speak("What should I search on Wikipedia?")
		q = STT.listen() or ""
	q = q.strip()
	if not q:
		return

	TTS.speak("Searching Wikipedia.")
	try:
		results = wikipedia.summary(q, sentences=2)
		TTS.speak("According to Wikipedia.")
		TTS.speak(results)
	except Exception:
		TTS.speak("Sorry, I couldn't find anything on Wikipedia.")


def search_about(query: str) -> None:
	q = _clean_query(query, ["search about", "search", "find about", "find"])
	if not q:
		TTS.speak("What should I search for?")
		q = STT.listen() or ""
	q = q.strip()
	if not q:
		return

	TTS.speak("Where should I search? Google, YouTube, or Wikipedia?")
	where = (STT.listen() or "").lower()
	if "youtube" in where:
		search_youtube(q)
	elif "wikipedia" in where:
		search_wikipedia(q)
	else:
		search_google(q)


def get_ip_address() -> None:
	try:
		ip = get("https://api.ipify.org", timeout=5).text
		TTS.speak(f"Your IP address is {ip}")
	except Exception:
		TTS.speak("Sorry, I couldn't fetch your IP address.")


