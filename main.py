#!/usr/bin/env python3
"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes a single one-line excuse -- the words a developer blurts out in
the first second after deleting the production database -- to
/output/entry.txt.

The line is built as a two-beat blurt: a reassuring denial ("I only
dropped the table called test") that collapses on the table's own name
("test_production"), so the punchline lands inside the line itself.
Python 3.13, standard library only, no dependencies.
"""

import os

ENTRY = "I only dropped the table called test. ...It was named test_production."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
