"""config.py

All user-customizable settings live here.

Privacy note:
- This repo ships with ONLY example data.
- Do not put your real phone numbers/contacts in git.
"""

from __future__ import annotations

# ==============================
# Assistant identity
# ==============================

# Change this to anything: "Jarvis", "Friday", "Alexa", etc.
ASSISTANT_NAME: str = "Assistant"

# ==============================
# Speech settings
# ==============================

TTS_RATE: int = 200
TTS_VOICE_INDEX: int = 1

STT_PHRASE_TIME_LIMIT: int = 10

# ==============================
# WhatsApp / Contacts (EXAMPLE)
# ==============================

# Put your real contacts in: resources/contacts.csv (ignored by git)
CONTACTS_CSV_PATH: str = "resources/contacts.csv"

# Your own number (used when user says "myself")
# Keep this empty in public repos.
USER_PHONE_NUMBER: str = ""

# Country code for WhatsApp numbers if you store 10-digit local numbers in CSV.
DEFAULT_COUNTRY_CODE: str = "+91"

# Signature appended to outgoing messages
MESSAGE_SIGNATURE: str = f"...message by {ASSISTANT_NAME}..."

# ==============================
# System actions
# ==============================

SYSTEM_ACTION_DELAY: int = 5

# ==============================
# Debug
# ==============================

DEBUG: bool = False

