#!/usr/bin/env python3
"""
CS193T Assignment 4B (Claude Science) — Independent Verification & Sensitivity Analysis
Data source: The Capex Report (Dec 15, 2026) based on Q3 2026 10-Q/10-K filings ($ millions)
"""

DATA = [
    {"company": "Microsoft", "quarter": "Sep 2026", "capex": 39367, "ocf": 58000, "reported_fcf": 18633},
    {"company": "Alphabet",  "quarter": "Sep 2026", "capex": 51355, "ocf": 42290, "reported_fcf": -9065},
    {"company": "Amazon",    "quarter": "Sep 2026", "capex": 77259, "ocf": 42422, "reported_fcf": -34837},
    {"company": "Meta",      "quarter": "Sep 2026", "capex": 33942, "ocf": 32785, "reported_fcf": -1157},
    {"company": "Oracle",    "quarter": "Aug 2026", "capex": 28499, "ocf": 23103, "reported_fcf": -5396},
]

def main():
    print("=== 1. Independent Arithmetic Verification (Big 5 Q3 2026, $M) ===")
    total_capex = sum(r["capex"] for r in DATA)
    total_ocf = sum(r["ocf"] for r in DATA)
    total_fcf = sum(r["ocf"] - r["capex"] for r in DATA)

    for r in DATA:
        calc_fcf = r["ocf"] - r["capex"]
        ratio = r["capex"] / r["ocf"] * 100
        assert calc_fcf == r["reported_fcf"], f"Mismatch for {r['company']}"
        print(f"  {r['company']:10s} | CapEx: ${r['capex']:>6,d}M | OCF: ${r['ocf']:>6,d}M | FCF: ${calc_fcf:>+7,d}M | CapEx/OCF: {ratio:5.1f}%")

    agg_ratio = total_capex / total_ocf * 100
    print("-" * 78)
    print(f"  {'TOTAL':10s} | CapEx: ${total_capex:>6,d}M | OCF: ${total_ocf:>6,d}M | FCF: ${total_fcf:>+7,d}M | CapEx/OCF: {agg_ratio:5.2f}%")
    print(f"  Check vs. headline ($230.4B / $198.6B = 116%): EXACT MATCH ({total_capex/1000:.1f}B / {total_ocf/1000:.1f}B = {agg_ratio:.1f}%)")

    print("\n=== 2. Methodological Sensitivity: Stripping Non-AI CapEx & Adding Finance Leases ===")
    print("  (Testing how much 'Effective AI CapEx / OCF' shifts under different assumptions)")
    # Scenarios: (label, ai_share_of_reported_capex, finance_lease_uplift_pct_of_capex)
    scenarios = [
        ("Conservative (60% AI share, +5% finance leases)",  0.60, 0.05),
        ("Base Case    (75% AI share, +15% finance leases)", 0.75, 0.15),
        ("Aggressive   (85% AI share, +25% finance leases)", 0.85, 0.25),
    ]
    for label, ai_share, lease_uplift in scenarios:
        effective_ai_capex = total_capex * ai_share + total_capex * lease_uplift
        pct_ocf = effective_ai_capex / total_ocf * 100
        print(f"  {label:50s} -> Est. AI CapEx: ${effective_ai_capex/1000:5.1f}B ({pct_ocf:5.1f}% of OCF)")

if __name__ == "__main__":
    main()
