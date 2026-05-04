"""src.modules.PythonJokes

Tells a random joke.
"""

from __future__ import annotations

import pyjokes

from src import TextToSpeech as TTS


def jokes() -> None:
	try:
		joke = pyjokes.get_joke()
		TTS.speak(joke)
	except Exception:
		TTS.speak("Sorry, I couldn't fetch a joke right now.")


