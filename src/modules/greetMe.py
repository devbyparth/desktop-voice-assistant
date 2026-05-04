"""src.modules.greetMe

Greets the user when the assistant starts.
"""

from __future__ import annotations

from datetime import datetime

from config import ASSISTANT_NAME
from src import TextToSpeech as TTS


def greet_me() -> None:
	hour = int(datetime.now().hour)

	if 0 <= hour < 12:
		greet = "Good Morning"
	elif 12 <= hour < 18:
		greet = "Good Afternoon"
	else:
		greet = "Good Evening"

	TTS.speak([
		f"{greet}!",
		f"I am {ASSISTANT_NAME}.",
		"How can I help you?",
	])


