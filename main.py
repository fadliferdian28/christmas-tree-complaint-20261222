import os

ENTRY = (
    "I've held your crooked star since December 1st, been watered late "
    "and climbed by the cat twice \u2014 and at 6 a.m. you want me "
    "sparkling for photos like I got Christmas Eve off."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    assert 1 <= len(ENTRY) <= 200
    main()
