#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (round 2).

Brief: a small program whose only output is a single line, the funniest
excuse for being late to work. A judge weighs how well the excuse lands
as a joke, how fresh the twist is, and how easily it could be said out
loud to a manager; the best line makes lateness sound both ridiculous
and believable. Round 1 ranked near the bottom, so this is a completely
fresh concept, not a tweak.

Three original candidates drafted in this session:

1. CHOSEN: "Sorry I'm 47 minutes late: my six-year-old hid my car keys
   in the freezer, then ransomed them back for three extra bedtime
   stories and a written apology to the cat."
   Why it wins: concrete numbers (47 minutes, six-year-old, three
   stories), a visual hiding place (the freezer), an escalating
   mini-story (hide -> ransom -> absurd payment terms), and it is
   sayable to a manager in one breath. The written apology to the cat
   is the surprising final twist, and every beat is believable family
   chaos rather than a generic alarm or traffic joke.

2. REJECTED: "My neighbour's escaped parrot spent 38 minutes on my
   porch repeating my alarm until I paid it a cracker and apologised
   for snoozing, apparently it works weekends."
   Why rejected: funny image, but it leans on the overused alarm joke,
   the parrot repeating an alarm is harder to believe, and the
   "works weekends" tag lands after the laugh instead of building it.

3. REJECTED: "I was on time until the bus driver stopped for a runaway
   wedding cake, twelve bridesmaids chased it past my stop, and I got
   drafted as the only adult with a shopping bag."
   Why rejected: vivid, but three separate events crowd one line, it
   reads as a scene rather than an excuse, and a manager would not
   believe the narrator was drafted into a cake rescue.

The program prints the chosen line and, when MAKEFUN_OUTPUT_DIR is set
(as the grader sets it), also writes it to entry.txt in that directory.
Output is fully deterministic: no clock, no randomness, no network.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm 47 minutes late: my six-year-old hid my car keys in the "
    "freezer, then ransomed them back for three extra bedtime stories "
    "and a written apology to the cat."
)


def emit(line: str) -> None:
    """Print the single line and mirror it into the output directory.

    The grader runs with MAKEFUN_OUTPUT_DIR pointing at a fresh writable
    folder; entry.txt there holds exactly the same one line, readable by
    any user (mode 0644) as the sandbox rules require.
    """
    assert "\n" not in line and line.strip() == line
    print(line, flush=True)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod(path, 0o644)


def main() -> int:
    emit(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
