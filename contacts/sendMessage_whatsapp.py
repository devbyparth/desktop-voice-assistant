"""contacts.sendMessage_whatsapp

Send WhatsApp messages using voice prompts.

Privacy:
- This module does NOT contain any personal numbers.
- Put your contacts in resources/contacts.csv (ignored by git).
"""

from __future__ import annotations

import time

import pyautogui
import pywhatkit

from config import DEFAULT_COUNTRY_CODE, MESSAGE_SIGNATURE
from contacts.getContacts import extract_contacts
from src import SpeechToText as STT
from src import TextToSpeech as TTS


def _clean_name(text: str) -> str:
	t = (text or "").lower()
	for w in [
		"send",
		"message",
		"to",
		"my",
		"i want",
		"i wanna",
		"please",
	]:
		t = t.replace(w, " ")
	return " ".join(t.split()).strip()


def send_whatsapp_message() -> None:
	"""Interactive WhatsApp send flow."""
	TTS.speak("Who do you want to message?")
	spoken = STT.listen() or ""
	if not spoken:
		return

	name = _clean_name(spoken)
	if not name:
		TTS.speak("I didn't catch the name.")
		return

	TTS.speak(f"Confirm. Send message to {name}?")
	conf = (STT.listen() or "").lower()
	if any(w in conf for w in ["no", "cancel", "stop"]):
		TTS.speak("Cancelled.")
		return

	phone = extract_contacts(name)
	if not phone or "not in the contacts" in phone.lower() or "not found" in phone.lower():
		TTS.speak("I couldn't find that contact.")
		return

	TTS.speak("What is the message?")
	msg = STT.listen() or ""
	msg = msg.strip()
	if not msg:
		TTS.speak("Empty message cancelled.")
		return

	TTS.speak("Should I send it?")
	conf2 = (STT.listen() or "").lower()
	if any(w in conf2 for w in ["no", "cancel", "stop"]):
		TTS.speak("Cancelled.")
		return

	full_msg = f"{msg}\n{MESSAGE_SIGNATURE}"

	# Normalize number
	number = str(phone).strip()
	if number.startswith("+"):
		to_number = number
	else:
		to_number = f"{DEFAULT_COUNTRY_CODE} {number}".replace(" ", "")

	try:
		TTS.speak("Opening WhatsApp Web and sending.")
		pywhatkit.sendwhatmsg_instantly(to_number, full_msg)
		time.sleep(2)
		pyautogui.press("enter")
		time.sleep(2)
		TTS.speak("Message sent.")
	except Exception:
		TTS.speak("Sorry, I couldn't send the message.")


if __name__ == "__main__":
	send_whatsapp_message()


