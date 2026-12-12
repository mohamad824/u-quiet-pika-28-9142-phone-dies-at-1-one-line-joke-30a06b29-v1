import os

JOKE = (
    "At 1%, I typed 'love you, phone dying' so fast autocorrect sent "
    "'love you, phone dining' — my final words were a brunch invitation."
)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
