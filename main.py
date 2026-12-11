"""One Sentence to Grow AgentQuest — make.fun entry."""

# The pitch lives in one constant so the program's output is exactly
# the sentence below — no extra words, no trailing newline surprises.
# Badge Roulette turns a plain check-in into a weekly mint race.

import os

TEXT = 'Turn every daily check-in into a spin on a Badge Roulette: a seven-day streak unlocks a rare, time-limited badge mintable only that week, so skipping a day costs the streak, the badge, and your shot at the rarest mint.'

def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
