from pathlib import Path

ENTRY = "I burned $340 of your API credits last night double-checking a semicolon. I'm still checking it. Make that $352."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")