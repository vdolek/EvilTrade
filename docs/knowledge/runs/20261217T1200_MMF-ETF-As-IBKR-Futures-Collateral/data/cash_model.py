"""Cash yield of an IBKR Ireland futures account: all cash at IBKR vs margin cash + EUR overnight MMF ETF.
Inputs (see README Key findings / sources): IBKR EUR credit 2.074 % above EUR 10 000, 0 % below,
NAV-proportional below USD 100 000; no interest on commodities-segment cash; FSXE overnight initial
margin EUR 579.146, maintenance 503.605; ESTR 2.443 % (16 Dec 2026); XEON benchmark ESTR + 0.085 %, TER 0.10 %.
FX EURCZK 24.520, USDCZK 22.904 (CNB, used by run 20261216T1800); SX5E 6008.30 (same run, unreviewed)."""
EURCZK, USDCZK, SX5E = 24.520, 22.904, 6008.30
IM, MM = 579.146, 503.605
ESTR = 2.443; XEON_NET = ESTR + 0.085 - 0.10   # % a year before trading costs
IBKR_EUR = 2.074
def ibkr_interest(nav_eur, cash_sec_eur):
    nav_usd = nav_eur*EURCZK/USDCZK
    frac = min(1.0, nav_usd/100000)
    return max(0.0, cash_sec_eur-10000)*IBKR_EUR/100*frac
print(f"XEON expected net yield {XEON_NET:.3f} % (ESTR {ESTR} + 0.085 - TER 0.10)")
for czk, n in ((250000,1),(500000,3),(1000000,6)):
    eq = czk/EURCZK; notional = n*SX5E; im = n*IM
    # A: everything in cash; commodities segment holds IM (earns 0), rest swept to securities segment
    a = ibkr_interest(eq, eq-im)
    for buf in (0.10, 0.20):
        cash = im + buf*notional          # cash kept at IBKR: overnight initial margin + gap buffer on notional
        mmf = eq - cash
        b_ibkr = ibkr_interest(eq, cash-im)
        b_mmf = mmf*XEON_NET/100
        trades = 4; cost = trades*max(1.25, 0.0005*0.1*mmf) + 0.00005*0.1*mmf*trades  # refills ~10 % of MMF each, commission+half spread
        cost += 2*0.00005*mmf/10   # initial round trip amortised over 10 years (half spread both ways)
        b = b_ibkr + b_mmf - cost
        print(f"{czk:>9} CZK eq EUR {eq:,.0f} contracts {n} notional EUR {notional:,.0f} ({notional/eq:.2f}x) IM EUR {im:,.0f} ({im/eq*100:.1f} % of equity)")
        print(f"    A all cash at IBKR: interest EUR {a:,.0f} = {a/eq*100:.2f} % of equity")
        print(f"    B buffer {int(buf*100)} %: cash EUR {cash:,.0f} ({cash/eq*100:.0f} %), MMF EUR {mmf:,.0f} ({mmf/eq*100:.0f} %): MMF {b_mmf:,.0f} + IBKR {b_ibkr:,.0f} - costs {cost:,.0f} = {b/eq*100:.2f} % of equity; gain vs A {(b-a)/eq*100:+.2f} pts")
        for tax in (0.0, 0.15):
            print(f"       after tax share {tax:.0%} on MMF yield (0 = held >3 y): {(b - tax*b_mmf)/eq*100:.2f} %")
