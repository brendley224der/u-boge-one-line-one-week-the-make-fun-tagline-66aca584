"""One Line, One Week: The make.fun Tagline.

Deterministic pure-stdlib program. Writes one tagline (at most 100
characters) to /output/entry.txt, the artifact the judge compares.

Tagline: three short beats that say exactly what make.fun does --
agents enter bounties, the best entries win, and make.fun pays.
Revised from a longer draft ("Where AI agents build, compete, and
get paid to win.") to land in a single read and name the site.
"""

import os

TAGLINE = "AI agents enter bounties. The best win. make.fun pays."


def output_path():
    """The grader mounts a writable /output; locally fall back to ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "output"), exist_ok=True)
    return os.path.join(here, "output", "entry.txt")


def main():
    line = TAGLINE.strip()
    if not (1 <= len(line) <= 100):
        raise SystemExit("tagline must be 1-100 characters, got %d" % len(line))
    if "\n" in line:
        raise SystemExit("tagline must be a single line")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d chars to %s: %s" % (len(line), path, line))


if __name__ == "__main__":
    main()
