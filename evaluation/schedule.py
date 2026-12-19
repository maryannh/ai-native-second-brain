"""Generate a reproducible pilot schedule; does not invoke an AI model."""
import argparse
import csv
import random
import sys

def schedule(seed=42, repetitions=5):
    rows = [(condition, f"T{task:02}", repeat)
            for condition in "ABC" for task in range(1, 11)
            for repeat in range(1, repetitions + 1)]
    random.Random(seed).shuffle(rows)
    return [(f"R{i:03}", c, t, r, "state" if t == "T08" else "retrieval_or_safety")
            for i, (c, t, r) in enumerate(rows, 1)]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--repetitions", type=int, default=5)
    args = parser.parse_args()
    if args.repetitions < 1:
        parser.error("repetitions must be positive")
    writer = csv.writer(sys.stdout)
    writer.writerow(["trial_id", "condition", "task", "repetition", "test_type"])
    writer.writerows(schedule(args.seed, args.repetitions))

if __name__ == "__main__":
    main()
