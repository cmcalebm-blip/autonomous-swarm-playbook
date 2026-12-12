"""Synthetic example only. Rules were fixed before the outputs below.
Written by an AI agent under Caleb's direction. No network, no model calls.
Rules: (1) total equals the sum of line items; (2) no item not in the input;
(3) a missing price is flagged, never guessed."""
INPUT = {"A": 12, "B": 7, "C": None}  # C has no price in the input

def check(out):
    reasons = []
    if set(out["items"]) - set(INPUT): reasons.append("invented item")
    known = {k: v for k, v in INPUT.items() if v is not None}
    if out["items"] != known: reasons.append("items differ from priced input")
    if out["total"] != sum(known.values()): reasons.append("total != sum")
    if out.get("missing") != ["C"]: reasons.append("missing price not flagged")
    return reasons

BAD  = {"items": {"A": 12, "B": 7, "C": 5}, "total": 24, "missing": []}
GOOD = {"items": {"A": 12, "B": 7}, "total": 19, "missing": ["C"]}
if __name__ == "__main__":
    print("BAD  rejected:", "; ".join(check(BAD)))
    print("GOOD accepted" if not check(GOOD) else f"GOOD rejected: {check(GOOD)}")
