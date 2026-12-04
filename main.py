#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — writes the plan text to /output/entry.txt.

Deterministic, dependency-free, no network, no secrets.
"""
import os

PLAN = """The 5-Minute Desk Reset: one gentle routine a day, no equipment.
Mon 9:30 Neck & Eyes: chin tucks x8 (hold 3s); ear-to-shoulder stretch 15s each side; look 20 ft away for 20s, blink slowly x10.
Tue 11:00 Shoulders: roll shoulders back x10, then forward x10; squeeze shoulder blades, hold 5s x6; reach arms overhead, hold 10s.
Wed 13:30 Wrists & Hands: prayer stretch 15s; wrist circles x10 each way; spread fingers wide, hold 5s x5; shake hands 10s.
Thu 10:00 Posture: sit tall, feet flat; chest opener: hands clasped behind back, lift 10s x3; chin tuck plus shoulder roll x5.
Fri 15:00 Lower Back: seated side stretch 15s each side; gentle seated twist, hold 10s each side; stand, hands on hips, lean back gently 5s x3.
Sat 10:00 Full Reset: march in place 30s; slow neck rolls x5 each way; shoulder rolls x10; deep breaths x5.
Sun 18:00 Breathing Reset: inhale 4s, exhale 6s x5; drop shoulders x5; palms over closed eyes 30s. Stop if anything hurts."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)

if __name__ == "__main__":
    main()
