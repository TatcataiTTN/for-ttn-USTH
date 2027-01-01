# Spoken narration (podcast) — one JSON per lecture: build/podcast/say/<lid>.json
{"<slide number>": {"en": "spoken English text", "vi": "spoken Vietnamese text"}, ...}  (every slide of the lecture, keys = slide numbers as strings)
make_units.py uses this text (through speech.py, which still spells out leftovers) in place of the page script; a missing entry falls back to the page script.
