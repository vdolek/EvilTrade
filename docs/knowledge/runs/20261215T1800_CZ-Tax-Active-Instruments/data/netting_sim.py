"""Own calculation (evidence type `own`): value of netting losses between two strategy
families in the same year under Czech s. 10 rules (15 %, no carry-forward).
Two families, each half of the account, yearly gross return normal(mu, sigma), correlation rho.
'separate kinds' = tax 15 % * (max(0,a) + max(0,b)); 'same kind' = tax 15 % * max(0, a + b).
Output: expected yearly tax as % of the whole account, and the saving from netting.
Run: python3 -I netting_sim.py"""
import random, math
random.seed(20261215)
N = 200000
T = 0.15
print("mu_each sigma_each rho | tax separate | tax netted | saving (pp of account/yr)")
for mu in (0.0, 0.04, 0.08):
    for sig in (0.10, 0.20, 0.60):
        for rho in (0.0, 0.5):
            sep = net = 0.0
            for _ in range(N):
                z1 = random.gauss(0, 1); z2 = rho * z1 + math.sqrt(1 - rho * rho) * random.gauss(0, 1)
                a = 0.5 * (mu + sig * z1); b = 0.5 * (mu + sig * z2)
                sep += T * (max(0, a) + max(0, b)); net += T * max(0, a + b)
            sep /= N; net /= N
            print(f"{mu:6.2f} {sig:6.2f} {rho:4.1f} | {100*sep:8.2f} | {100*net:8.2f} | {100*(sep-net):6.2f}")
