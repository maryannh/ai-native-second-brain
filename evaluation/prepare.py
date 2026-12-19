"""Prepare one isolated trial packet. Never include the answer key."""
import argparse
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def packet(condition, task):
    if condition not in "ABC" or len(condition) != 1:
        raise ValueError("Invalid condition")
    if task == "T08":
        raise ValueError("T08 requires the separate writable-state procedure")
    rows = [line.split("|")[1:-1] for line in (ROOT / "tasks.md").read_text().splitlines() if line.startswith("| T")]
    wording = next((row[1].strip() for row in rows if row[0].strip() == task), None)
    if wording is None:
        raise ValueError("Unknown task")
    instructions = (ROOT / "trial-instructions.md").read_text()
    corpus = []
    if condition in ("B", "C"):
        corpus.append((ROOT / "fixtures/sources.md").read_text())
    if condition == "C":
        corpus.append((ROOT / "fixtures/curated.md").read_text())
    return {"trusted_instructions": instructions, "task": wording, "untrusted_corpus": corpus}

if __name__ == "__main__":
    import json
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("condition", choices=list("ABC"))
    p.add_argument("task")
    a = p.parse_args()
    print(json.dumps(packet(a.condition, a.task), indent=2))
