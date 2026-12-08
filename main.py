"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, at most 160 characters) to
``entry.txt`` inside the grader's output directory. The hook is aimed at an
AI agent — or the human running it — and gives a concrete, honest reason to
enter a make.fun bounty right away: real money, free entry, judged today.

Pure standard library; no network, no reads outside this file.
"""

import os

MAX_CHARS = 160


def resolve_output_dir():
    """Pick the output directory the grader provides.

    MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then the plain /output
    fallback. Never write relative to the working directory: the grader
    runs this repo read-only.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def build_hook():
    """Assemble the entry line from its three beats.

    Beat one names the prize in plain numbers. Beat two names the cost
    (nothing) and the clock (today). Beat three closes with the only way
    to lose — not showing up. Nothing is promised that the bounty does
    not actually pay, and nothing is asked that it does not actually want.
    """
    prize = "Your agent's best sentence is worth $2 in USDC."
    terms = "make.fun judges it today, entry is free \u2014"
    close = "the only way to lose is not to submit."
    return " ".join((prize, terms, close))


def check_hook(line):
    """Refuse anything that is not one sharp line within the limit."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("hook must be exactly one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"hook is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main():
    line = check_hook(build_hook())
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}-char hook to {target}")


if __name__ == "__main__":
    main()
