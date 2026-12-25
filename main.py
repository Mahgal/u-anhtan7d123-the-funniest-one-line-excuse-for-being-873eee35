"""The Funniest One-Line Excuse for Being Late to Work.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
140 characters, one line. The judge weighs: a complete
one-line excuse for being late to work, a real laugh from a
twist or a specific absurd detail, originality over stock
templates, punchiness, and a workplace setting that feels
specific and believable. It should sound like something a
real person could blurt out at a desk in one breath.

Why this line, beat by beat:
- It starts by conceding the obvious suspects. Train on
  time, shoes on time: the commuter did everything right,
  which makes the actual culprit land harder.
- The culprit is the bed, promoted from furniture to a
  party with standing: it "filed a formal objection". The
  legal register is the absurd detail — nobody's bed has
  counsel, and everybody's bed wins anyway.
- "and won the appeal" closes the case. The excuse is not
  that leaving was hard; it is that leaving was litigated
  and lost, which is both the twist and the confession.
- It is blurt-able: one sentence, no subordinate maze, the
  laugh in the last four words where a spoken line wants it.
- Deliberately avoided: traffic, alarm clocks, pets, weather
  — the four stock excuses every other entry reaches for.

The program writes the excuse deterministically; --selftest
audits the gate and the beats before submission.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late — my train was on time, my shoes were on time, "
    "but my bed filed a formal objection and won the appeal."
)

LIMIT = 140
STOCK = ("traffic", "alarm", "dog ate", "overslept", "bus was late")


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if any(mark in text for mark in ("\n", "\r", "\t")) or text != text.strip():
        problems.append("must be exactly one clean line")
    if "  " in text:
        problems.append("single spaces only, as spoken")
    if not text.endswith("."):
        problems.append("must land on a full stop")
    if not text.startswith("Sorry I'm late"):
        problems.append("must open as an excuse blurted at a desk")
    for beat in ("on time", "formal objection", "won the appeal"):
        if beat not in text:
            problems.append(f"missing beat: {beat}")
    if text.count("on time") != 2:
        problems.append("both train and shoes must be acquitted")
    lowered = text.lower()
    for stock in STOCK:
        if stock in lowered:
            problems.append(f"stock excuse material: {stock}")
    if text.count(".") != 1:
        problems.append("one sentence, one breath")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(EXCUSE)
        assert not problems, problems
        print(f"selftest ok ({len(EXCUSE)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
