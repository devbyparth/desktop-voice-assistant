"""src.modules.calculateAge

Interactive age calculator.

Important: This module should NOT run on import.
Call `calculate_age_interactive()` from main.
"""

from __future__ import annotations

from datetime import datetime
import random

from src import TextToSpeech as TTS


def calculate_age(birth_date: datetime, current_date: datetime) -> tuple[int, int, int]:
	years = current_date.year - birth_date.year
	months = current_date.month - birth_date.month
	days = current_date.day - birth_date.day

	if days < 0:
		months -= 1
		days += _days_in_month(birth_date.year, birth_date.month)
	if months < 0:
		years -= 1
		months += 12

	return years, months, days


def _days_in_month(year: int, month: int) -> int:
	if month == 2:
		leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
		return 29 if leap else 28
	if month in (4, 6, 9, 11):
		return 30
	return 31


def calculate_age_interactive() -> None:
	now = datetime.today()

	TTS.speak("Enter your birth month (e.g., Jan, January, 1):")
	month = _ask_month()

	TTS.speak("Enter your birth year (e.g., 2001):")
	year = _ask_int(min_value=1900, max_value=now.year)

	TTS.speak("Enter your birth day (1-31):")
	day = _ask_day(year, month)

	dob = datetime(year, month, day)
	y, m, d = calculate_age(dob, now)
	TTS.speak(f"Your age is {y} years, {m} months, and {d} days.")

	lived_days = (now - dob).days
	facts = [
		f"You are about {lived_days} days old.",
		f"You are about {lived_days // 7} weeks old.",
		f"You are about {int(lived_days / (365/12))} months old.",
	]
	TTS.speak(random.choice(facts))


def _ask_month() -> int:
	mapping = {
		"jan": 1,
		"january": 1,
		"feb": 2,
		"february": 2,
		"mar": 3,
		"march": 3,
		"apr": 4,
		"april": 4,
		"may": 5,
		"jun": 6,
		"june": 6,
		"jul": 7,
		"july": 7,
		"aug": 8,
		"august": 8,
		"sep": 9,
		"sept": 9,
		"september": 9,
		"oct": 10,
		"october": 10,
		"nov": 11,
		"november": 11,
		"dec": 12,
		"december": 12,
	}

	while True:
		raw = input("Month: ").strip().lower()
		if raw.isdigit() and 1 <= int(raw) <= 12:
			return int(raw)
		for k, v in mapping.items():
			if k in raw:
				return v
		TTS.speak("Please enter a valid month.")


def _ask_int(*, min_value: int, max_value: int) -> int:
	while True:
		raw = input("Year: ").strip()
		if raw.isdigit():
			val = int(raw)
			if min_value <= val <= max_value:
				return val
		TTS.speak("Please enter a valid number.")


def _ask_day(year: int, month: int) -> int:
	max_day = _days_in_month(year, month)
	while True:
		raw = input("Day: ").strip()
		if raw.isdigit() and 1 <= int(raw) <= max_day:
			return int(raw)
		TTS.speak(f"Please enter a valid day (1-{max_day}).")


