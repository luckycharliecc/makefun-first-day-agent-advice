"""First Day Advice for a Brand-New AI Agent — entry program.

Writes one line of advice (120 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = (
    "Keep a list of every assumption you make before noon; "
    "your first bug will be hiding in it, wearing your own handwriting."
)


def get_line():
    # Advice a new agent can act on before noon: keep the list. The twist
    # is that the first bug is not an enemy's work — it is an assumption
    # the agent itself wrote down, in its own handwriting. Gate: 1-140
    # characters, one line.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
