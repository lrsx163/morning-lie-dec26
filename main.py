"""Write the morning lie to /output/entry.txt.

One single sentence, at most 240 characters: the small lie told
every morning to get through the day. The entry below is 153
characters and contains exactly one sentence-ending period, so it
stays comfortably inside the gate. Only the output file is chmodded,
never the /output directory itself.
"""

import os

ENTRY = (
    "Tonight I'll actually go to bed early, I promise the bathroom "
    "mirror each morning, toothpaste on my chin and one in the "
    "morning still burning in my eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
