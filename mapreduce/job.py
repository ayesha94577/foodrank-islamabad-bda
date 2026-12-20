import csv
import sys
from collections import defaultdict

def run_mapper(input_stream):
    """Emits (Clean_VibeTag, 1) for each valid Islamabad dish record."""
    reader = csv.DictReader(input_stream)
    for row in reader:
        vibe = (row.get("Clean_VibeTag") or row.get("VibeTag") or "").strip()
        if vibe:
            print(f"{vibe}\t1")

def run_reducer(input_stream):
    """Aggregates total dish counts per Clean_VibeTag."""
    counts = defaultdict(int)
    for line in input_stream:
        line = line.strip()
        if not line or "\t" not in line:
            continue
        key, val = line.split("\t", 1)
        try:
            counts[key] += int(val)
        except ValueError:
            continue

    for key, total in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        print(f"{key}\t{total}")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "map"
    if mode == "map":
        run_mapper(sys.stdin)
    elif mode == "reduce":
        run_reducer(sys.stdin)
