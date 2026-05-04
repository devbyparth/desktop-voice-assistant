"""main.py

Entry point for the AI Voice Assistant.

Run:
	python main.py
"""

from __future__ import annotations

import sys

from config import ASSISTANT_NAME, DEBUG
from src import SpeechToText as STT, TextToSpeech as TTS


def _debug(msg: str) -> None:
	if DEBUG:
		print(f"[DEBUG] {msg}")


def main() -> None:
	print(f"\n=== AI Voice Assistant ({ASSISTANT_NAME}) ===\n")

	# Greeting
	from src.modules.greetMe import greet_me

	greet_me()

	while True:
		try:
			query = STT.listen()
			if not query:
				continue

			_debug(f"query={query!r}")

			# --- App open/close ---
			if "open" in query:
				from src.modules.AppOpenClose import open_apps

				open_apps(query)
				continue

			if "close" in query:
				from src.modules.AppOpenClose import closing_apps

				closing_apps(query)
				continue

			# --- Web/search ---
			if "wikipedia" in query:
				from src.modules.SearchOnline import search_wikipedia

				search_wikipedia(query)
				continue

			if "youtube" in query and "control" in query and "enable" in query:
				from src.modules.YouTube_controls import youtube_controls

				youtube_controls()
				continue

			if "youtube" in query:
				from src.modules.SearchOnline import search_youtube

				search_youtube(query)
				continue

			if "google" in query:
				from src.modules.SearchOnline import search_google

				search_google(query)
				continue

			if "search" in query:
				from src.modules.SearchOnline import search_about

				search_about(query)
				continue

			# --- Now info ---
			if "temperature" in query:
				from src.modules.aboutNow import temperature_now

				temperature_now(query)
				continue

			if "time" in query:
				from src.modules.aboutNow import speak_current_time

				speak_current_time(query)
				continue

			if "ip address" in query:
				from src.modules.SearchOnline import get_ip_address

				get_ip_address()
				continue

			# --- Fun ---
			if "joke" in query or "laugh" in query:
				from src.modules.PythonJokes import jokes

				jokes()
				continue

			# --- Age ---
			if "age" in query:
				from src.modules.calculateAge import calculate_age_interactive

				calculate_age_interactive()
				continue

			# --- WhatsApp ---
			if "send" in query and "message" in query:
				from contacts.sendMessage_whatsapp import send_whatsapp_message

				send_whatsapp_message()
				continue

			# --- System ---
			if "shutdown" in query:
				from src.modules.SystemControls import shutdown_system

				shutdown_system()
				continue

			if "restart" in query:
				from src.modules.SystemControls import restart_system

				restart_system()
				continue

			# --- Exit ---
			if any(w in query for w in ["bye", "goodbye", "exit", "quit"]):
				TTS.speak(f"Goodbye!")
				raise SystemExit(0)

			# Fallback
			TTS.speak("I heard you, but I don't have a command for that yet.")

		except KeyboardInterrupt:
			print("\nExiting...")
			break
		except SystemExit:
			break
		except Exception as exc:
			_debug(f"error={exc!r}")
			TTS.speak("Sorry, something went wrong.")


if __name__ == "__main__":
	main()

