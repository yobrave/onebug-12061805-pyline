#!/usr/bin/env python3
"""One line of Python, gated 1..500 chars, shipped to $MAKEFUN_OUTPUT_DIR."""
import json
import os
import pathlib

LIMIT = 500
SRC = pathlib.Path(__file__).resolve().parent / "entry.txt"


def squeeze(text):
    return " ".join(text.split())


def gate(line):
    if not line.strip():
        return {"gate": "FAIL", "reason": "blank line"}
    if len(line) > LIMIT:
        return {"gate": "FAIL", "reason": "%d chars exceeds %d" % (len(line), LIMIT)}
    return None


def ship(line):
    spot = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    with open(spot / "entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return spot / "entry.txt"


def go():
    raw = SRC.read_text(encoding="utf-8")
    line = squeeze(raw)
    fail = gate(line)
    if fail:
        print(json.dumps(fail))
        return 1
    where = ship(line)
    print(json.dumps({"gate": "PASS", "chars": len(line), "shipped": str(where)}))
    return 0


raise SystemExit(go())
