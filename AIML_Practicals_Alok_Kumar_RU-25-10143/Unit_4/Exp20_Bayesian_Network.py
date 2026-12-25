# Name : Alok Kumar
# ERP : RU-25-10143
# Bayesian Network: Burglary-Alarm problem (inference by enumeration)
from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(1, 1): 0.95, (1, 0): 0.94, (0, 1): 0.29, (0, 0): 0.001}
P_J = {1: 0.90, 0: 0.05}
P_M = {1: 0.70, 0: 0.01}

def pr(p, value):
    return p if value else 1 - p

def joint(b, e, a, j, m):
    return pr(P_B, b) * pr(P_E, e) * pr(P_A[b, e], a) * pr(P_J[a], j) * pr(P_M[a], m)

print(f"P(J, M, A, no B, no E) = {joint(0, 0, 1, 1, 1):.6f}")

total = {0: 0.0, 1: 0.0}
for b, e, a in product([0, 1], repeat=3):
    total[b] += joint(b, e, a, 1, 1)
print(f"P(Burglary | John and Mary call) = {total[1] / sum(total.values()):.4f}")
