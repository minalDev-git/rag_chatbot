import re
from pathlib import Path

# Cleaning text doc for ingestion.

print("Pre-processing...")

def clean_text(text):
    text = text.replace("\r\n","\n").replace("\r","\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}","\n\n",text)
    return text.strip()

def read_txt(path: Path):
    return path.read_text(encoding="utf-8")

def convert_doc(source):
    """Accept either a Path (file) or raw text string and return cleaned text."""
    # If raw text is provided, clean and return
    if isinstance(source, str):
        return clean_text(source)

    # Otherwise treat as Path-like
    path = Path(source)
    if not path.exists():
        print(f"File not found: {path}")
        return None

    suffix = path.suffix.lower()
    if suffix == ".txt":
        text = read_txt(path)
    else:
        print(f"Skip unsupported file: {path.name}")
        return None

    return clean_text(text)