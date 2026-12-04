#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — writes the plan to /output/entry.txt.

One short routine per day, five minutes or less, no equipment, all at
your desk. Safe, gentle moves only: nothing that strains, nothing that
needs supervision.
"""

import os

PLAN = """7-Day Desk-Break Plan: 5 min a day, no equipment, all at your desk.

Mon 10:00 — Neck & shoulders: chin tucks, hold 5 sec x5; shoulder rolls, 10 each way; ear-to-shoulder stretch, 15 sec each side.
Tue 11:30 — Eye rest: 20-20-20 — every 20 min look 20 ft away for 20 sec; close eyes, blink slowly x10; cup palms over closed eyes, 30 sec.
Wed 14:00 — Posture reset: sit tall, squeeze shoulder blades, hold 5 sec x8; seated spine twist, 15 sec each side; stand, reach arms up 10 sec.
Thu 15:30 — Hips & back: seated knee lifts x8 each leg; ankle circles, 10 each way; hands on desk, gentle hip hinge, hold 10 sec x3.
Fri 10:30 — Wrists & hands: prayer stretch, 15 sec; finger spreads x10; wrist circles, 10 each way; shake hands loose, 10 sec.
Sat 09:00 — Breathing reset: inhale 4 sec, exhale 6 sec, x6 breaths; drop shoulders on each exhale; finish with 3 slow neck rolls.
Sun 16:00 — Full reset: repeat your favourite move from each day, 30 sec each, then 1 min slow breathing. Rest well."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PLAN)
    print(f"wrote {path} ({len(PLAN)} chars)")


if __name__ == "__main__":
    main()
