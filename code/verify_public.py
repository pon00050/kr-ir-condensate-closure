#!/usr/bin/env python
"""Check this repository's numbers. Standard library only. Exit 1 on any failure.

    python code/verify_public.py                  # offline: fingerprints + every number that rests on the KNOC file
    python code/verify_public.py --fetch          # also download Korea's UN Comtrade records to ./source_cache/ on
                                                  #   YOUR machine and recompute the customs-based checks
    python code/verify_public.py --from-dir DIR   # the same, from responses you already saved in DIR

The UN Comtrade responses are not redistributed here (permission was requested on 2026-12-08);
data/comtrade_queries.csv lists each query address and the fingerprint of the response as retrieved on
2026-08-27. A fresh download may differ (revisions, row order), so totals are compared, not bytes.
"""
import csv, hashlib, json, pathlib, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "data"
FAIL = []


def check(ok, label, detail=""):
    print(("  PASS  " if ok else "  FAIL  ") + label + (f"  [{detail}]" if detail else ""))
    if not ok:
        FAIL.append(label)


def sha(b):
    return hashlib.sha256(b).hexdigest()


print("[1] fingerprints")
listed = dict(reversed(ln.split("  ", 1)) for ln in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines())
bad = [r for r, h in listed.items() if not (ROOT / r).is_file() or sha((ROOT / r).read_bytes()) != h]
check(not bad, f"{len(listed)} files match SHA256SUMS.txt", ", ".join(bad[:5]))

print("[2] the KNOC file (published here)")
H = {r["metric"]: r["value"] for r in csv.DictReader(open(D / "headline.csv", encoding="utf-8"))}
kb = (D / "knoc_crude_imports_by_country.csv").read_bytes().decode("utf-8")
check(sha(kb.encode("cp949")) == H["knoc_original_file_sha256"], "the KNOC CSV converts back to the exact file KNOC published")
K = list(csv.reader(kb.splitlines()))
hdr, Y = K[0], {int(r[0]): r for r in K[1:] if r and r[0].strip().isdigit()}
num = lambda s: float(s.replace(",", "")) if s.strip() not in ("", "-") else None
iq, iv = hdr.index("이란(물량)"), hdr.index("이란(금액)")
q17 = num(Y[2017][iq])
bpd = q17 * 1000 / 365
check(f"{q17:.0f}" == H["knoc_iran_2017_thousand_bbl"] and f"{bpd:.0f}" == H["knoc_iran_2017_bpd"],
      "Korea imported 147,873 thousand barrels from Iran in 2017 = 405,132 b/d", f"{bpd:,.1f}")
check(f"{100 * 178000 / bpd:.1f}" == H["r2_2017_pct"], "condensate share 2017 = 43.9%")
q18 = num(Y[2018][iq])
aug, jul = 190000 / (q18 * 1000 / 243), 190000 / (q18 * 1000 / 212)
check(f"{100 * aug:.1f}" == H["r2_2018_aug_pct"] and f"{100 * jul:.1f}" == H["r2_2018_jul_pct"], "2018 share 69.2-79.3%")
tq = sum(num(Y[2017][j]) or 0 for j, h in enumerate(hdr) if h.endswith("(물량)"))
check(f"{100 * q17 / tq:.2f}" == H["iran_share_barrels_2017_pct"], "Iran = 13.22% of Korea's crude by barrels, 2017")
check(f"{bpd / 0.13 / 1e6:.2f}" == H["implied_iran_exports_at_13pct"], "'13% of Iran's exports' implies 3.12 million b/d")
check(178000 <= bpd, "ceiling test: 178,000 b/d fits inside KNOC's total")
check(not any("합계" in h for h in hdr), "no total column, so summing countries cannot double-count")
check("아틀란티스(물량)" not in hdr, "NONSENSE control: an invented country column is absent")
check(num(Y[2020][iq]) is None, "KNOWN NIL: KNOC 2020 Iran cell is empty")
for y, k, d in ((2016, 111942, 306690), (2017, 147873, 405132), (2018, 58202, 159458), (2019, 33230, 91041)):
    check(num(Y[y][iq]) == k and round(k * 1000 / 365) == d, f"home-page table {y}: {k:,} thousand bbl = {d:,} b/d")
Qt = list(csv.DictReader(open(D / "eia_quotes.csv", encoding="utf-8")))
check(any("178,000 b/d" in q["sentence"] for q in Qt), "the EIA sentences used are present verbatim", f"{len(Qt)}")
Q = list(csv.DictReader(open(D / "comtrade_queries.csv", encoding="utf-8")))
check(len(Q) == 22 and all(q["query_url"].startswith("https://comtradeapi.un.org/public/v1/preview/") for q in Q),
      "22 Comtrade query addresses listed (Korea <- Iran and <- World, 2010-2020)")

mode = "--fetch" if "--fetch" in sys.argv else ("--from-dir" if "--from-dir" in sys.argv else None)
if not mode:
    print("\n  NOTE  customs-based checks (0.10% value agreement, 8.18 bbl/t, tonnage series) need --fetch")
else:
    cache = pathlib.Path(sys.argv[sys.argv.index("--from-dir") + 1]) if mode == "--from-dir" else ROOT / "source_cache"
    cache.mkdir(exist_ok=True)
    print(f"[3] Korea's customs records ({mode})")
    C, same = {}, 0
    for q in Q:
        p = cache / ("q_" + hashlib.sha1(q["query_url"].encode()).hexdigest()[:16] + ".json")
        if not p.exists() and mode == "--fetch":
            for attempt in range(4):
                try:
                    p.write_bytes(urllib.request.urlopen(q["query_url"], timeout=120).read())
                    break
                except OSError:
                    time.sleep(5 * (attempt + 1))
            time.sleep(1)
        if not p.exists():
            check(False, f"response for {q['partner']} {q['year']} available")
            continue
        raw = p.read_bytes()
        same += sha(raw) == q["raw_sha256"]
        rows = json.loads(raw).get("data") or []
        t = [r for r in rows if str(r.get("motCode")) == "0" and str(r.get("partner2Code")) == "0"]
        C[(int(q["partner_code"]), int(q["year"]))] = t[0] if t else None
    print(f"  NOTE  {same} of {len(Q)} responses byte-identical to the 2026-08-27 retrieval (information only)")
    v = lambda p, y: C[(p, y)]["primaryValue"]
    wt = lambda p, y: C[(p, y)]["netWgt"]
    d17 = (num(Y[2017][iv]) * 1000 - v(364, 2017)) / v(364, 2017)
    check(f"{100 * d17:+.2f}" == H["value_diff_2017_pct"], "two Korean records agree on 2017 import VALUE to +0.10%", f"{100 * d17:+.3f}%")
    tv = sum(num(Y[2017][j]) or 0 for j, h in enumerate(hdr) if h.endswith("(금액)"))
    dw = (tv * 1000 - v(0, 2017)) / v(0, 2017)
    check(f"{100 * dw:+.2f}" == H["world_value_diff_2017_pct"], "Korea's 2017 world total agrees to +0.10%", f"{100 * dw:+.3f}%")
    dens = q17 * 1000 / (wt(364, 2017) / 1000)
    check(f"{dens:.2f}" == H["implied_density_2017"], "KNOC barrels / customs tonnes = 8.18 bbl per tonne", f"{dens:.3f}")
    check(num(Y[2017][iv]) / v(364, 2017) < 0.01, "UNIT control: KNOC amounts read as dollars fail by ~1000x")
    check(C[(364, 2020)] is None, "KNOWN NIL: customs Korea <- Iran 2020 has no total")
    for y, want in ((2016, 14.00), (2017, 18.07), (2018, 7.15), (2019, 3.87)):
        check(round(wt(364, y) / 1e9, 2) == want, f"customs: Korea <- Iran {y} = {want} Mt")

print()
if FAIL:
    print(f"VERIFY FAILED: {len(FAIL)} check(s)")
    sys.exit(1)
print("VERIFY OK")
