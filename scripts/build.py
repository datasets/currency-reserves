"""Build data/*.csv from the IMF COFER download in archive/ (world totals, quarterly)."""
import csv, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
CUR = [("usd", "CI_USD"), ("eur", "CI_EUR"), ("cny", "CI_CNY"), ("jpy", "CI_JPY"), ("gbp", "CI_GBP"),
       ("cad", "CI_CAD"), ("aud", "CI_AUD"), ("chf", "CI_CHF"), ("other", "CI_OTHC")]
QEND = {"Q1": "03-31", "Q2": "06-30", "Q3": "09-30", "Q4": "12-31"}
src = [r for r in csv.DictReader(open(os.path.join(A, "cofer.csv"), encoding="utf-8-sig"))
       if r["COUNTRY"] == "G001" and r["FREQUENCY"] == "Q"]
share, value, totals, imputed = {}, {}, {}, {}
for r in src:
    q, cur, ind, kind, v = r["TIME_PERIOD"], r["FXR_CURRENCY"], r["INDICATOR"], r["TYPE_OF_TRANSFORMATION"], float(r["OBS_VALUE"])
    if ind == "AFXRA" and kind == "SHRO_PT":
        share.setdefault(q, {})[cur] = v
    elif ind == "AFXRA" and kind == "NV_USD":
        value.setdefault(q, {})[cur] = v
    elif kind == "NV_USD" and cur == "CI_T" and ind in ("TFXRA", "UFXRA"):
        totals.setdefault(q, {})[ind] = v
    elif ind == "TFXRA_IMP":
        imputed[q] = v
quarters = sorted(share)


def qdate(q):
    y, k = q.split("-")
    return f"{y}-{QEND[k]}"


with open(os.path.join(D, "currency-shares.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "quarter"] + [c for c, _ in CUR])
    for q in quarters:
        w.writerow([qdate(q), q] + [f"{share[q][code]:.2f}" if code in share[q] else "" for _, code in CUR])
with open(os.path.join(D, "reserves.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "quarter", "total_reserves", "allocated_reserves", "unallocated_reserves", "imputed_share"] + [f"{c}_reserves" for c, _ in CUR])
    for q in quarters:
        t, v = totals.get(q, {}), value.get(q, {})
        b = lambda x: "" if x is None else f"{x / 1e9:.1f}"
        w.writerow([qdate(q), q, b(t.get("TFXRA")), b(v.get("CI_T")), b(t.get("UFXRA")), f"{imputed[q]:.2f}" if q in imputed else ""] + [b(v.get(code)) for _, code in CUR])
print(len(quarters), quarters[0], quarters[-1])
