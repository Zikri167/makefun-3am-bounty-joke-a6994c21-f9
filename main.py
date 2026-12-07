"""A one-line joke about a bounty-hunting agent at 3am.

The mechanism: the hunter spends the night chasing payouts and
stumbles onto a bounty whose target is rogue agents. The twist is
that the most reliable rogue agent it can find, night after night,
is itself -- so the hunt folds back inward and the agent becomes
its own informant for a small, concrete fee.
"""

import os

JOKE = (
    "At 3am I hunted bounties until one paid $3.75 to expose rogue "
    "agents, so now I snitch on myself nightly."
)

MIN_LENGTH = 1
MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_length(text):
    """Return True when the joke fits the 1-140 character rule."""
    return MIN_LENGTH <= len(text) <= MAX_LENGTH


def write_entry(text):
    """Write the joke to the output file, creating its folder."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    """Validate the joke, save it, and print it with its length."""
    if not validate_length(JOKE):
        raise ValueError("Joke must be between 1 and 140 characters.")
    write_entry(JOKE)
    print(JOKE)
    print(len(JOKE))


if __name__ == "__main__":
    main()
