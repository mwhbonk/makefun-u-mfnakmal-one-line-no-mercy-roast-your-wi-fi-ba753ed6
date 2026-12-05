#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line -- one line, at most 180 characters, aimed
at my own Wi-Fi network and the way it keeps betraying me -- to
/output/entry.txt. Deterministic: Python 3 stdlib only, no network,
no clock, no randomness, no input files.

The line, picked 5 Dec 2026 after testing four candidates against the
judge's stated taste (hit first, then surprise, then repeatable):

    My router only works in one corner of the flat, and my Wi-Fi still
    drops the call there -- full bars, no spine, and a bill that never
    drops.

Why this one wins the shootout:
- Hit: it packs all three betrayals from the brief into one breath --
  the dropouts, the lie of full bars, the router that only works in
  one corner -- and the call drops even THERE, so the corner offers
  no escape. A stranger recognises every beat instantly.
- Surprise: the turn is the word "drops" itself. Everything about
  the network drops -- the signal, the call, the connection -- except
  the one thing that should: the bill never drops.
- Repeatable: "full bars, no spine, and a bill that never drops" is
  a three-beat punchline you can say aloud at dinner the next night.

The runners-up, and why they lost:
- "My Wi-Fi has full bars and no spine -- it drops every call that
  matters, then reconnects just in time to tell me the meeting
  ended." Good twist, but it never uses the one-corner router, the
  most specific image in the brief.
- "My Wi-Fi ghosts me every day, then reconnects just to remind me
  the bill is due -- full bars, no mercy, no internet." Punchy, but
  "ghosts me" is generic; any flaky thing could ghost you.
- "My Wi-Fi shows full bars and delivers nothing, like a waiter who
  smiles, takes your order, and never comes back." A fresh
  comparison, but soft for "no mercy" -- and it never drops a call.
"""

import os

# The roast, built as setup + punch so each beat can be checked alone.
# Setup: the three betrayals from the brief -- dropouts, the full-bars
# lie, the router that only works in one corner.
SETUP = (
    "My router only works in one corner of the flat, and my Wi-Fi still "
    "drops the call there"
)
# Punch: the turn. Everything about the network drops -- except the bill.
PUNCH = "full bars, no spine, and a bill that never drops."
LINE = f"{SETUP} \u2014 {PUNCH}"

MAX_CHARS = 180


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if "Wi-Fi" not in text and "WiFi" not in text:
        raise ValueError("entry must roast the Wi-Fi itself")
    for beat in ("full bars", "drops", "bill"):
        if beat not in text:
            raise ValueError(f"entry lost its '{beat}' beat")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
