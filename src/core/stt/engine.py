"""src.core.stt.engine

Speech-to-Text (STT) wrapper around the `SpeechRecognition` library.

Notes:
- Uses Google Speech Recognition (requires internet).
- PyAudio may be required for microphone access.
"""

from __future__ import annotations

from typing import Optional

import speech_recognition as sr


class STT:
	def __init__(self, phrase_time_limit: int = 10) -> None:
		self._recognizer = sr.Recognizer()
		self._phrase_time_limit = phrase_time_limit

	def listen(self, prompt: str = "Listening...") -> Optional[str]:
		"""Listen from default microphone and return recognized text (lowercased)."""
		try:
			with sr.Microphone() as source:
				print(prompt)
				self._recognizer.adjust_for_ambient_noise(source, duration=1)
				audio = self._recognizer.listen(
					source,
					timeout=None,
					phrase_time_limit=self._phrase_time_limit,
				)
			return self._recognize(audio)
		except KeyboardInterrupt:
			return None
		except OSError as e:
			print(f"Microphone error: {e}")
			return None

	def _recognize(self, audio) -> Optional[str]:
		try:
			text = self._recognizer.recognize_google(audio)
			return text.lower().strip()
		except sr.UnknownValueError:
			return None
		except sr.RequestError:
			print("Speech API request failed (check internet).")
			return None

	def set_phrase_time_limit(self, limit: int) -> None:
		self._phrase_time_limit = limit


_stt_instance: Optional[STT] = None


def get_stt() -> STT:
	global _stt_instance
	if _stt_instance is None:
		from config import STT_PHRASE_TIME_LIMIT

		_stt_instance = STT(phrase_time_limit=STT_PHRASE_TIME_LIMIT)
	return _stt_instance


