"""Roberts lines at Roberts' recommended prices (owner's request 2 Dec 2026): proposal only, changes nothing.

Retail = list "Rec Retail" x 1.1, trade = list "Rec Trade" x 1.1, cost = list "Price" x 1.1 (already in Shopify), to the cent.
Baseline = reports/roberts-price-list-2026-11-18.csv (applied and verified 26 Nov 2026; live check 2 Dec: no variant repriced since).
Flags what breaks the playbook: trade or retail under the Roberts floor (30% margin, 25% where B&B sells it), under cost,
trade discount over the 20% cap, retail dearer than the competitor on file. Writes reports/roberts-rrp-proposal-2026-12-02.{csv,md}.
"""
import csv, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
norm = lambda s: re.sub(r"[^A-Z0-9]", "", (s or "").upper())
ALIAS = {"RD30W": "RD30"}; PICK = {"RDXD1016": "long collar"}       # same matching as roberts_price_list_2026_11.py
pl = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(HERE, "..", "supplier-sync", "roberts-price-list-2026-11-18.csv"))): pl[norm(r["sku"])].append(r)
def list_row(sku):
    rs = pl.get(ALIAS.get(norm(sku), norm(sku)), [])
    if len(rs) > 1 and norm(sku) in PICK: rs = [r for r in rs if PICK[norm(sku)] in r["desc"]]
    return rs[0] if rs else None
gst = lambda x: round(float(x) * 1.1 + 1e-9, 2); mg = lambda p, c: round((p - c) / p * 100, 1)
rows = []
for r in csv.DictReader(open(os.path.join(HERE, "reports", "roberts-price-list-2026-11-18.csv"))):
    L = list_row(r["sku"]) if r["list_desc"] else None
    if not L: continue                                              # 26 variants not on the list: untouched
    cost, price, trade = float(r["new_cost"]), float(r["new_price"]), float(r["trade_price"])
    assert abs(cost - gst(L["cost_ex"])) < 0.006, r["sku"]
    fm = 0.75 if cost / float(r["floor"]) > 0.725 else 0.70          # 25% floor on lines B&B also sells, else 30%
    nr, nt = gst(L["rec_retail_ex"]), gst(L["rec_trade_ex"]); flags = []
    if nt <= cost: flags.append("trade under cost")
    elif mg(nt, cost) < (1 - fm) * 100 - 0.05: flags.append("trade under floor")
    if nr <= cost: flags.append("retail under cost")
    elif mg(nr, cost) < (1 - fm) * 100 - 0.05: flags.append("retail under floor")
    if nt >= nr: flags.append("trade not below retail")
    elif (1 - nt / nr) > 0.2005: flags.append("trade discount over 20% cap")
    if r["competitor"] != "Roberts RRP" and r["comp_price"] and nr > float(r["comp_price"]) + 0.005: flags.append(f"dearer than {r['competitor']} ${float(r['comp_price']):,.2f}")
    rows.append(dict(sku=r["sku"], product=r["product"], variant=r["variant"], cost=cost, floor_margin=int((1 - fm) * 100), old_price=price, new_price=nr,
        price_change=round(nr - price, 2), margin=mg(nr, cost), old_band=r["new_band"], old_trade=trade, new_trade=nt, trade_change=round(nt - trade, 2),
        trade_off_pct=round((1 - nt / nr) * 100, 1), trade_margin=mg(nt, cost), flags="; ".join(flags), vid=r["vid"], pid=r["pid"]))
w = csv.DictWriter(open(os.path.join(HERE, "reports", "roberts-rrp-proposal-2026-12-02.csv"), "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
m = lambda x: f"${x:,.2f}"; nm = lambda r: r["product"] + ("" if r["variant"] == "Default Title" else " / " + r["variant"]) + f" ({r['sku']})"
H = "| Item | Cost inc GST | Retail now -> new (margin) | Trade now -> new (margin) | Flag |\n|---|---|---|---|---|\n"
line = lambda r: f"| {nm(r)} | {m(r['cost'])} | {m(r['old_price'])} -> {m(r['new_price'])} ({r['margin']}%) | {m(r['old_trade'])} -> {m(r['new_trade'])} ({r['trade_margin']}%) | {r['flags']} |"
tab = lambda rs: H + "\n".join(line(r) for r in rs) + "\n"
has = lambda s: [r for r in rows if s in r["flags"]]; cnt = lambda f: sum(1 for r in rows if f(r))
med = lambda xs: sorted(xs)[len(xs) // 2]
md = ["# Roberts lines at Roberts' recommended prices: proposal (2 Dec 2026)\n",
 f"{len(rows)} variants on the 18 Nov list. Retail = Rec Retail + GST, trade = Rec Trade + GST. Costs are already list + GST. **Nothing has been changed in Shopify.**\n",
 "| What | Variants |\n|---|---|\n" + "\n".join(f"| {k} | {v} |" for k, v in [
  ("Retail up", cnt(lambda r: r["price_change"] > 0.004)), ("Retail down", cnt(lambda r: r["price_change"] < -0.004)),
  ("Trade up", cnt(lambda r: r["trade_change"] > 0.004)), ("Trade down", cnt(lambda r: r["trade_change"] < -0.004)),
  ("Typical retail margin", f"{med([r['margin'] for r in rows])}%"), ("Typical trade margin", f"{med([r['trade_margin'] for r in rows])}%"),
  ("Trade under cost", len(has("trade under cost"))), ("Trade under our floor", len(has("trade under floor"))),
  ("Retail under cost or floor", len(has("retail under"))), ("Trade discount over the 20% cap", len(has("over 20% cap"))),
  ("Retail dearer than a competitor on file", len(has("dearer than")))]) + "\n",
 "## Trade price under cost or under our floor\n", tab(sorted(has("trade under"), key=lambda r: r["trade_margin"])),
 "## Retail under cost or under our floor\n", tab(sorted(has("retail under"), key=lambda r: r["margin"])),
 "## Trade discount over the 20% cap (list looks odd)\n", tab(sorted(has("over 20% cap") + has("not below retail"), key=lambda r: -r["trade_off_pct"])),
 "## Retail dearer than a competitor on file\n", tab(sorted(has("dearer than"), key=lambda r: -r["new_price"])),
 "## Biggest retail rises\n", tab(sorted(rows, key=lambda r: -r["price_change"])[:20]),
 "## Biggest trade price changes\n", tab(sorted(rows, key=lambda r: -abs(r["trade_change"]))[:20]),
 "Every variant: `roberts-rrp-proposal-2026-12-02.csv`.\n"]
open(os.path.join(HERE, "reports", "roberts-rrp-proposal-2026-12-02.md"), "w").write("\n".join(md))
print("\n".join(md[1:3])); print({k: len(has(k)) for k in ("trade under cost", "trade under floor", "retail under cost", "retail under floor", "over 20% cap", "not below retail", "dearer than")})
