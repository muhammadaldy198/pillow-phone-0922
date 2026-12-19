from pathlib import Path

# Pillow alibi, accomplice mechanism. The pillow is not a
# witness, it committed the act: it hid his phone at 6 AM and
# he has been negotiating with a cushion ever since. Victim is
# the sleeper, actor is the pillow, consequence is ongoing,
# unlike the courtroom exhibit line or the snooze-button alibi,
# which only testify; this pillow pleads guilty with pride.
LINE = (
    "I hid his phone inside myself at 6 AM. He has been "
    "negotiating with a cushion ever since."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "negotiating" not in LINE:
        raise ValueError("the consequence is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
