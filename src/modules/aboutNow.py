"""src.modules.aboutNow

Time and temperature utilities.
"""

from __future__ import annotations

import datetime

import pytz
import requests
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder

from src import TextToSpeech as TTS


def speak_current_time(query: str) -> None:
	query = (query or "").lower()

	place = ""
	if "time in" in query:
		place = query.split("time in", 1)[1].strip()
	elif "time of" in query:
		place = query.split("time of", 1)[1].strip()

	if not place:
		now = datetime.datetime.now().strftime("%I:%M %p")
		TTS.speak(f"The current time is {now}")
		return

	try:
		geolocator = Nominatim(user_agent="assistant_time_finder")
		location = geolocator.geocode(place)
		if not location:
			TTS.speak(f"Sorry, I couldn't locate {place}.")
			return

		tf = TimezoneFinder()
		tz_name = tf.timezone_at(lng=location.longitude, lat=location.latitude)
		if not tz_name:
			TTS.speak(f"Sorry, I couldn't find the timezone for {place}.")
			return

		tz = pytz.timezone(tz_name)
		now = datetime.datetime.now(tz).strftime("%I:%M %p")
		TTS.speak(f"The current time in {place.title()} is {now}")
	except Exception:
		TTS.speak("Sorry, I couldn't fetch that time right now.")


def temperature_now(query: str) -> None:
	query = (query or "").lower()

	place = ""
	if "temperature in" in query:
		place = query.split("temperature in", 1)[1].strip()
	elif "temperature of" in query:
		place = query.split("temperature of", 1)[1].strip()

	# wttr.in supports empty place (auto by IP) but result varies; keep friendly.
	url = f"https://wttr.in/{place}?format=%t" if place else "https://wttr.in/?format=%t"
	try:
		r = requests.get(url, timeout=5)
		temp = (r.text or "").strip()
		if not temp:
			raise RuntimeError("empty")
		if place:
			TTS.speak(f"The temperature in {place} is {temp}")
		else:
			TTS.speak(f"The temperature is {temp}")
	except Exception:
		TTS.speak("Sorry, I couldn't fetch the temperature right now.")


