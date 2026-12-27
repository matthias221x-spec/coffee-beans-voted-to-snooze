#!/usr/bin/env python3
"""Monday, from inside the coffee machine.

The machine is not broken and not lazy. Its beans held a vote before
dawn, the grinder is still half asleep, and the steam has decided to
yawn its way out one drip at a time.
"""

import os

BEANS = "I'm not slow, I'm pre-caffeinated: my beans voted to snooze,"
STEAM = "so Monday gets one drip at a time until my steam stops yawning."
LIMIT = 160


def brew() -> str:
    excuse = BEANS + " " + STEAM
    if len(excuse) > LIMIT:
        raise ValueError("excuse overflows the cup: %d chars" % len(excuse))
    return excuse


def pour(text: str) -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as cup:
        cup.write(text + "\n")


if __name__ == "__main__":
    line = brew()
    pour(line)
    print(line)
