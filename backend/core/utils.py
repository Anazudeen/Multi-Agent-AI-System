# backend/core/utils.py- -Basic helpers used across system.
import json
import datetime

def timestamp():
    return datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

def to_json(o):
    return json.dumps(o, indent=4, ensure_ascii=False)

def clean_text(t: str):
    return t.replace("\n", " ").strip()
