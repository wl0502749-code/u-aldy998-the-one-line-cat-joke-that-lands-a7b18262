"""The One-Line Cat Joke That Lands.

Writes a single one-line cat joke (under 200 characters) to /output/entry.txt.
"""

import os

JOKE = (
    "My cat finally learned to fetch \u2014 he brings me the remote, "
    "drops it in his water bowl, then stares at me like I'm the one "
    "who doesn't understand technology."
)


def main() -> None:
    joke = JOKE.strip()
    assert 1 <= len(joke) <= 200, f"joke is {len(joke)} chars"
    assert joke.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)
    print(joke)


if __name__ == "__main__":
    main()
