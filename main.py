from pathlib import Path

TEXT = "We locked ourselves in after the deadbolt offered us a permanent job inside, off the key hook, not proud of how fast we said yes."


def main():
    data = TEXT.encode("utf-8")
    if not TEXT.strip() or len(TEXT) > 130:
        raise ValueError("entry text must be 1-130 non-whitespace characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
