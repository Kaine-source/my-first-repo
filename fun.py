"""
A bit of fun for a first repository — a tiny terminal toy.

Run it directly to get an ASCII banner and a random dev joke:
    python fun.py
"""

import random

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are 10 types of people: those who understand binary, and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "Why did the developer go broke? Because they used up all their cache.",
    "!false — it's funny because it's true.",
    "Why do Java developers wear glasses? Because they don't C#.",
    "In order to understand recursion, you must first understand recursion.",
]

BANNER = r"""
  __  __         __ _          _
 |  \/  |_   _  / _(_)_ __ ___| |_
 | |\/| | | | || |_| | '__/ __| __|
 | |  | | |_| ||  _| | |  \__ \ |_
 |_|  |_|\__, ||_| |_|_|  |___/\__|
         |___/     _
   _ __ ___ _ __   ___
  | '__/ _ \ '_ \ / _ \
  | | |  __/ |_) | (_) |
  |_|  \___| .__/ \___/
           |_|
"""


def random_joke():
    """Return a random joke from the list."""
    return random.choice(JOKES)


if __name__ == "__main__":
    print(BANNER)
    print(random_joke())
