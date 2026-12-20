"""One-line out-of-office auto-reply entry.

Prints the line and best-effort writes it to /output/entry.txt.
Always exits 0.
"""

import os

LINE = (
    "Thanks for your email. I'm out of office until Monday — urgent "
    "matters go to Marcus, who said my job looked easy and now has my "
    "inbox and my 9 a.m. standup."
)


def main():
    line = LINE.strip()
    if len(line) > 200:  # brief gate; never fail the run over it
        line = line[:200].rstrip()
    print(line)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
