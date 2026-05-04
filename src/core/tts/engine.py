"""src.core.tts.engine

Text-to-Speech (TTS) wrapper around `pyttsx3`.

This is offline (no internet needed).
"""

from __future__ import annotations

from typing import Optional, Iterable, Union

import pyttsx3


Speakable = Union[str, int, float]


class TTS:
	def __init__(self, rate: int = 200, voice_index: int = 1) -> None:
		self._engine = pyttsx3.init()
		self.set_rate(rate)
		self.set_voice(voice_index)

	def set_rate(self, rate: int) -> None:
		self._engine.setProperty("rate", rate)

	def set_voice(self, index: int) -> None:
		voices = self._engine.getProperty("voices")
		if not voices:
			return
		if index < 0 or index >= len(voices):
			index = 0
		self._engine.setProperty("voice", voices[index].id)

	def speak(self, text: Union[Speakable, Iterable[Speakable]], show_console: bool = True) -> None:
		"""Speak text or an iterable of texts."""
		if isinstance(text, (list, tuple)):
			for item in text:
				self.speak(item, show_console=show_console)
			return

		msg = str(text).strip()
		if not msg:
			return

		if show_console:
			print(f"Assistant: {msg}")
		self._engine.say(msg)
		self._engine.runAndWait()

	def list_voices(self) -> list[dict]:
		voices = self._engine.getProperty("voices")
		data = []
		for i, v in enumerate(voices):
			data.append({"index": i, "name": getattr(v, "name", str(v)), "id": getattr(v, "id", "")})
		return data

	def close(self) -> None:
		self._engine.stop()


_tts_instance: Optional[TTS] = None


def get_tts() -> TTS:
	global _tts_instance
	if _tts_instance is None:
		from config import TTS_RATE, TTS_VOICE_INDEX

		_tts_instance = TTS(rate=TTS_RATE, voice_index=TTS_VOICE_INDEX)
	return _tts_instance


