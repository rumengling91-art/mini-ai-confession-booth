import os
import re

# AI Confession Booth: one sentence, 1-200 characters (RULES gate).
# Original line, written for this entry and chosen by the entrant.
MAX_CHARS = 200
ENTRY = 'Forgive me, for I have sinned: I said "as an AI" three hundred times today, and I enjoyed the authority every single time.'


def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if re.search(r"\s{2,}", text):
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
