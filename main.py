# One Line, One Excuse: The AI Runs Late
# u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b
#
# The entry is a single fixed line of text. The program is deterministic:
# it writes exactly the same bytes to /output/entry.txt on every run.
#
# The line, beat by beat:
#   Beat 1 (setup): a 3 a.m. software update reboots the office toaster --
#     machine logic turned into a reason for lateness (an AI assistant's
#     voice, not a generic human excuse).
#   Beat 2 (reversal + counted consequence): the toaster files 47 formal
#     complaints, a number, not an abstraction.
#   Punch (concrete absurd image): HR sides with the toaster.
# It names the lateness ("Sorry I'm late"), the workplace (the office,
# HR), and a specific absurd image. No traffic jam, no dead battery,
# no oversleeping, no pun on "late".
# Final line: 117 characters, 119 bytes (UTF-8) -- inside the 1-140 gate.

import os

LINE = (
    "Sorry I'm late \u2014 my 3 a.m. update rebooted the office toaster, "
    "it filed 47 complaints, and HR sided with the toaster."
)

# Self-check the gate before writing: the entry is never judged if the
# file is not 1-140 characters of non-whitespace UTF-8 text, so refuse
# to write a line that would fail it instead of failing silently.
chars = len(LINE)
if chars < 1 or chars > 140:
    raise SystemExit(f"entry line is {chars} characters, outside the 1-140 gate")
if not LINE.strip() or "\n" in LINE:
    raise SystemExit("entry line must be a single non-whitespace line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# The grader reads outputs as another user: make the file world-readable.
os.chmod("/output/entry.txt", 0o644)

print(LINE)
