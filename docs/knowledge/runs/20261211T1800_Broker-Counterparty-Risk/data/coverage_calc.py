"""Own calculation (run 20261211T1800): account sizes vs investor compensation limits.

EUR/CZK is an ASSUMPTION (range 23 to 26), not verified in this run (CNB fixing page
returned an error). The conclusion does not depend on it: even at 20 CZK/EUR the largest
account (100 000 CZK) is EUR 5 000, a quarter of the lowest limit.
Limits as printed by the sources (see sources.md): ICF Cyprus min(90 %, EUR 20 000) [2];
KDPW Poland 100 % up to EUR 3 000 + 90 % above, max EUR 20 100 [11]; ICCL Ireland 90 %,
max EUR 20 000 [12].
"""

def icf(claim):   # Cyprus ICF / Irish ICS: 90 % capped at 20 000
    return min(0.9 * claim, 20_000)

def kdpw(claim):  # Poland: 100 % to 3 000, 90 % above, covered assets capped at 22 000
    c = min(claim, 22_000)
    return min(c, 3_000) + 0.9 * max(c - 3_000, 0)

print(f"{'CZK':>8} {'EUR/CZK':>7} {'EUR':>7} {'ICF/ICCL pays':>13} {'KDPW pays':>9} {'uncovered ICF':>13} {'uncovered KDPW':>14}")
for czk in (1_000, 2_000, 5_000, 50_000, 100_000):
    for rate in (23.0, 26.0):
        eur = czk / rate
        print(f"{czk:>8} {rate:>7.1f} {eur:>7.0f} {icf(eur):>13.0f} {kdpw(eur):>9.0f} {eur-icf(eur):>13.0f} {eur-kdpw(eur):>14.0f}")
print("Account size at which the ICF cap binds: EUR", round(20_000/0.9), "= CZK", round(20_000/0.9*23), "to", round(20_000/0.9*26))
