"""Check the published counts. No model calls, original tasks, or network access."""

import csv
from pathlib import Path

FIELDS = ["cases", "repair_pass", "retry_pass", "repair_only", "retry_only"]


def partition(total, repair, retry, repair_only, retry_only):
    """Return the only possible 2x2 table, or reject inconsistent margins."""
    if total <= 0 or not all(0 <= k <= total for k in
                             (repair, retry, repair_only, retry_only)):
        raise ValueError("Counts out of range.")
    both = repair - repair_only
    if both != retry - retry_only:
        raise ValueError("The two estimates of shared passes disagree.")
    neither = total - (both + repair_only + retry_only)
    if min(both, neither) < 0:
        raise ValueError("Impossible overlap for this many cases.")
    return both, repair_only, retry_only, neither


def read_counts(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream))
    if len(rows) != 2 or rows[0] != FIELDS or len(rows[1]) != len(FIELDS):
        raise ValueError("Expected one summary row and the published header.")
    return tuple(map(int, rows[1]))


if __name__ == "__main__":
    source = Path(__file__).resolve().parent / "docs" / "results.csv"
    try:
        counts = read_counts(source)
        both, only_a, only_b, neither = partition(*counts)
    except (OSError, ValueError, csv.Error) as exc:
        raise SystemExit(f"Invalid summary: {exc}") from exc

    n, repair, retry, _, _ = counts
    print(f"Both {both} | Repair only {only_a} | Retry only {only_b} | Neither {neither}")
    print(f"Repair {repair}/{n} | Retry {retry}/{n} | Net wins {only_a - only_b:+d}")
    print(f"Different outcomes {only_a + only_b}/{n} | Hindsight ceiling {n - neither}/{n}")
    print("Arithmetic only. The original evaluation is private.")
