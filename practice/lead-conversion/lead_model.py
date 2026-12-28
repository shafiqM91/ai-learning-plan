"""Lead conversion model. Plain Python, nothing to install.

Run:  python lead_model.py past-leads.csv later-leads.csv
Learns from the first file, then is marked on the second, which it has never seen.
All data in this folder is invented.
"""
import csv, math, sys

# What the model may look at. Each one must be known BEFORE the sale is decided.
FEATURES = ["referral", "website", "event", "fast_reply", "asked_price", "site_visit"]


def row_to_x(r):
    return [
        1.0,  # starting point
        float(r["source"] == "Referral"),
        float(r["source"] == "Website"),
        float(r["source"] == "Event"),  # a cold call is the case where all three are 0
        float(float(r["reply_hours"]) <= 4),
        float(r["asked_price"] == "yes"),
        float(r["site_visit"] == "yes"),
    ]


def read(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    for n, r in enumerate(rows, 2):
        if r["won"] not in ("0", "1"):
            sys.exit(f"STOPPED: {path} row {n}: 'won' must be 0 or 1, found '{r['won']}'")
        if r["source"] not in ("Referral", "Website", "Event", "Cold call"):
            sys.exit(f"STOPPED: {path} row {n}: unknown source '{r['source']}'")
    return rows


def chance(w, x):
    return 1 / (1 + math.exp(-sum(a * b for a, b in zip(w, x))))


def solve(a, b):
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                f = m[k][i] / m[i][i]
                m[k] = [u - f * v for u, v in zip(m[k], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def train(rows, steps=25, penalty=1.0):
    """Logistic regression. The small penalty stops wild weights when data is thin."""
    X = [row_to_x(r) for r in rows]
    y = [int(r["won"]) for r in rows]
    k = len(X[0])
    w = [0.0] * k
    for _ in range(steps):
        p = [chance(w, x) for x in X]
        g = [sum((y[i] - p[i]) * X[i][j] for i in range(len(X))) - (penalty * w[j] if j else 0) for j in range(k)]
        h = [[sum(p[i] * (1 - p[i]) * X[i][a] * X[i][b] for i in range(len(X))) + (penalty if a == b and a else 0)
              for b in range(k)] for a in range(k)]
        w = [a + d for a, d in zip(w, solve(h, g))]
    return w


def miss(ps, ys):
    """Brier score: average squared miss. Lower is better."""
    return sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(ys)


def main(past, later):
    old, new = read(past), read(later)
    w = train(old)
    base = sum(int(r["won"]) for r in old) / len(old)
    ps = [chance(w, row_to_x(r)) for r in new]
    ys = [int(r["won"]) for r in new]

    print(f"Learned from {len(old)} past leads. Simple guess: every lead has a {base:.0%} chance.\n")
    print("Weights (copy these into the sheet)")
    for name, v in zip(["start"] + FEATURES, w):
        print(f"  {name:<12}{v:>7.2f}")

    print(f"\nMarked on {len(new)} later leads")
    print(f"  Average miss, simple guess: {miss([base] * len(ys), ys):.3f}")
    print(f"  Average miss, model:        {miss(ps, ys):.3f}   (lower is better)")

    print("\nWhen it says a chance, does that happen?")
    print("  Model said     Leads  Average said  Really won")
    for lo, hi in ((0, .1), (.1, .25), (.25, .5), (.5, 1.01)):
        g = [(p, y) for p, y in zip(ps, ys) if lo <= p < hi]
        if g:
            print(f"  {lo:>4.0%} to {min(hi, 1):>4.0%}  {len(g):>5}  {sum(p for p, _ in g)/len(g):>12.0%}  "
                  f"{sum(y for _, y in g)/len(g):>10.0%}")

    n = len(new) // 5
    top = sorted(zip(ps, ys), key=lambda t: -t[0])[:n]
    print(f"\nIf you can only call {n} of {len(new)}:")
    print(f"  Best {n} by the model: {sum(y for _, y in top)} sales")
    print(f"  Any {n} at random:     about {n * sum(ys) / len(ys):.0f} sales")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use: python lead_model.py past-leads.csv later-leads.csv")
    main(sys.argv[1], sys.argv[2])
