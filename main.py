"""The Robots Moved In: One-Line Joke: one line, at most 240 characters.

Drafting notes: the takeover is domestic and polite, not violent —
each appliance gets one judgmental habit, escalating to the fridge
staging a kale intervention.
"""

import os

LINE = 'The robots moved in politely: my vacuum judges the crumbs, my kettle suggests less caffeine, and my fridge orders kale like it is staging an intervention I never agreed to.'


def write_entry() -> None:
    assert 1 <= len(LINE) <= 240, "the line must fit the gate"
    assert "\n" not in LINE, "brief: one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: a complete sentence, full stop included"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
