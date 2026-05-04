"""contacts.getContacts

Loads a contacts CSV and returns the phone number for a given name.

CSV format (example):
	Name,Phone Number
	Mom,9999999999
"""

from __future__ import annotations

import os

import pandas as pd

from config import CONTACTS_CSV_PATH, USER_PHONE_NUMBER
from src import SpeechToText as STT
from src import TextToSpeech as TTS


def extract_contacts(name_for_message: str) -> str:
	name = (name_for_message or "").strip().lower()
	if not name:
		return "Contact name is empty"

	# Special keyword
	if name in {"myself", "me"}:
		if USER_PHONE_NUMBER:
			return USER_PHONE_NUMBER
		return "USER_PHONE_NUMBER is not set in config.py"

	if not os.path.exists(CONTACTS_CSV_PATH):
		return f"Contacts file not found: {CONTACTS_CSV_PATH}"

	try:
		df = pd.read_csv(CONTACTS_CSV_PATH)
	except Exception as e:
		return f"Failed to read contacts file: {e}"

	if "Name" not in df.columns or "Phone Number" not in df.columns:
		return "Invalid contacts CSV format. Required columns: Name, Phone Number"

	df["Name_lower"] = df["Name"].astype(str).str.lower()
	rows = df[df["Name_lower"].str.contains(name, na=False)]

	if len(rows) == 0:
		return f"The name '{name_for_message}' is not in the contacts."

	if len(rows) > 1:
		# Ask user to narrow down
		TTS.speak("Multiple contacts found. Please say more details.")
		for _, r in rows.iterrows():
			print("-", r["Name"])
		details = STT.listen() or ""
		rows2 = rows[rows["Name_lower"].str.contains(details.lower(), na=False)]
		if len(rows2) == 1:
			rows = rows2
		elif len(rows2) == 0:
			return "No match after clarification."
		else:
			return "Still multiple matches after clarification."

	phone = str(rows["Phone Number"].values[0]).strip()
	return phone


