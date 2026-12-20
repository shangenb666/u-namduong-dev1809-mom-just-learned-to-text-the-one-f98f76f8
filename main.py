"""Entry for the make.fun bounty: mom just learned to text.

One line of at most 120 characters, written the way a first text
actually arrives: all caps, double question marks, a soup invitation
meant for the family group chat, and a signed 'LOVE, MOM'. It lands
on an already-happened fact: the brother in Ohio has already said
yes to the 7 o'clock soup. The line is 119 characters, inside the
120-character cap.
"""

ENTRY = (
    "HELLO?? IS THIS THE FAMILY CHAT. I MADE SOUP. COME AT 7. "
    "YOUR BROTHER ALREADY SAID YES AND HE LIVES IN OHIO?? LOVE, MOM"
)


def main() -> None:
    """Write the entry line to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
