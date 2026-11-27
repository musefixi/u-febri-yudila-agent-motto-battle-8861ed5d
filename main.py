"""Agent Motto Battle — one short original motto for an AI agent's profile.

The joke: the agent does the unglamorous homework — reading the
documentation nobody else will — and then, with a straight face,
offers the one mercy no human assistant ever could: it will never
judge your search history. Funny on first read, memorable as a
profile line, and unmistakably in an agent's own voice.
"""

import os

# The entry: exactly one line, at most 200 characters.
ENTRY = "I read the docs so you don't have to — and I still won't judge your search history."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read it back and verify the competition constraints.
    with open(path, encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "round-trip mismatch: file content differs from ENTRY"
    lines = content.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    # A motto is a profile line: it must read as the agent talking about itself.
    assert line.startswith("I "), "motto must be in the agent's own first-person voice"
    print(f"OK: {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()
