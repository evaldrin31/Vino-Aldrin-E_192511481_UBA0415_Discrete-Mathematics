# Task 3: PDNF and PCNF of F and G, checked for all 8 input states
# Vino Aldrin E, 192511481
from itertools import product
def imp(a, b): return not a or b
F = lambda p, q, r: (p and q) or (not p and r)
G = lambda p, q, r: imp(p, q) and imp(q, r)
def minterm(i): return "(" + " & ".join(v if i >> k & 1 else "~" + v for v, k in zip("pqr", (2, 1, 0))) + ")"
def maxterm(i): return "(" + " | ".join("~" + v if i >> k & 1 else v for v, k in zip("pqr", (2, 1, 0))) + ")"
def value(text, p, q, r):
    return bool(eval(text.replace("~", " not ").replace("&", " and ").replace("|", " or ")))
for name, f in (("F", F), ("G", G)):
    states = list(product((False, True), repeat=3))
    ones = [i for i, s in enumerate(states) if f(*s)]
    zeros = [i for i in range(8) if i not in ones]
    pdnf = "|".join(minterm(i) for i in ones)
    pcnf = "&".join(maxterm(i) for i in zeros)
    good = all(value(pdnf, *s) == value(pcnf, *s) == bool(f(*s)) for s in states)
    print(name, "PDNF = sum", ones, " PCNF = product", zeros)
    print("  PDNF:", pdnf.replace("|(", " | ("))
    print("  PCNF:", pcnf.replace("&(", " & ("))
    print("  all 8 states agree:", good)
