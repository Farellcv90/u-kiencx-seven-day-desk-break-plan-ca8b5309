#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, with stretches, eye rest, posture work and a breathing reset.
Every move is gentle and desk-safe (seated or standing beside the
chair; no floor work, no deep bends, no neck full-circles).
"""

from pathlib import Path

PLAN = (
    "7-DAY DESK-BREAK PLAN \u2014 5 min/day, no equipment. "
    "Move slowly; stop if anything hurts.\n"
    "Day 1 \u2014 Neck & shoulders, 10:30: chin tucks x10 (3s hold). "
    "Neck half-circles 30s each way. Shoulder rolls x10 back. "
    "Arms overhead 20s.\n"
    "Day 2 \u2014 Eyes, 11:00: 20-20-20: every 20 min look 20 ft away "
    "for 20s. Eye circles 30s each way. Palms on closed eyes 30s.\n"
    "Day 3 \u2014 Posture, 14:00: sit tall. Shoulder-blade squeeze x10 "
    "(5s hold). Seated twist 20s each side. Stand, reach up 20s, "
    "roll back x5.\n"
    "Day 4 \u2014 Breathing, 15:30: box breathing x5: in 4s, hold 4s, "
    "out 4s, hold 4s. Drop shoulders on each exhale. "
    "End with one slow breath.\n"
    "Day 5 \u2014 Lower back & hips, 10:30: seated figure-four 30s each "
    "side. Knee-to-chest 20s each side. Hip circles 30s each way.\n"
    "Day 6 \u2014 Wrists & hands, 11:00: prayer stretch 20s, reverse "
    "prayer 20s. Wrist circles 30s each way. Finger spreads x10, "
    "shake loose 10s.\n"
    "Day 7 \u2014 Full reset, 14:00: best move from each day: neck, "
    "eyes, posture, breath. 1 min each. End with box breathing x3."
)


def main() -> None:
    text = PLAN
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} out of range 1-1000")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # The plan must stay a full seven-day plan: one line per day.
    for day in range(1, 8):
        if f"Day {day} " not in text:
            raise ValueError(f"entry is missing Day {day}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(encoded)
    print(f"Wrote {len(text)} chars ({len(encoded)} bytes) to {out}")


if __name__ == "__main__":
    main()
