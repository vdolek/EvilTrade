# Own calculation (low confidence): a long-only momentum factor UCITS ETF bought once and held,
# against VWCE bought once and held. Both are securities held > 3 years, so both are tax-exempt
# under the time test; both pay the same deposit FX (0.15 % in and out) and spreads, which cancel
# out to first order and are ignored here. Only gross return and TER differ.
# Scenario: benchmark gross 7 %. Momentum ETF gross 5.5 / 7.0 / 8.0 % (pessimistic, base, optimistic).
bench_g, bench_ter = 0.07, 0.0014
mom_ter = 0.0025   # IWMO total expense ratio per factsheet Nov 2026
for acct in (2000, 5000, 50000, 100000):
    for yrs in (1, 3, 5, 10):
        b = acct*(1+bench_g-bench_ter)**yrs
        row = [f"{acct:>7} {yrs:>3}y bench {b:>9.0f}"]
        for g in (0.055, 0.07, 0.08):
            m = acct*(1+g-mom_ter)**yrs
            if yrs <= 3:  # gain taxed at 15 % if sold within 3 years and proceeds > 100 000 CZK limit not usable (U-14)
                pass
            row.append(f"mom {g*100:.1f}%: {m:>9.0f} ({m-b:+.0f})")
        print("  ".join(row))
print("Held > 3 years both are exempt. Within 3 years both would be taxed alike (both securities), so the gap is the same order.")
