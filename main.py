from pathlib import Path

# Pillow alibi, receipt-chain mechanism. The pillow sold
# the alarm slot and kept the receipt, so the sleeper's
# morning is now someone else's. Actor pillow, victim
# sleeper, consequence receipt #8841 paid.
LINE = (
    "I sold his 6 AM alarm to the cat, receipt #8841. "
    "He negotiated with the snooze button instead."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "receipt" not in LINE:
        raise ValueError("the receipt is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
