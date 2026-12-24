# UBA0415 Assignment 1: checks the answers with truth tables and small domains
from itertools import product
imp = lambda a, b: not a or b
def rows(n): return list(product([True, False], repeat=n))
def kind(f, n):
    v = [f(*r) for r in rows(n)]
    return 'tautology' if all(v) else 'contradiction' if not any(v) else 'contingency, false for ' + str([''.join('T' if x else 'F' for x in r) for r in rows(n) if not f(*r)])
def same(f, g, n): return all(f(*r) == g(*r) for r in rows(n))
def valid(prem, concl, n): return [''.join('T' if x else 'F' for x in r) for r in rows(n) if all(p(*r) for p in prem) and not concl(*r)]
print('Task 1')
print(' (a) [(p->q)&(q->r)]->(p->r):', kind(lambda p, q, r: imp(imp(p, q) and imp(q, r), imp(p, r)), 3))
print(' (b) (p&q)->p:             ', kind(lambda p, q: imp(p and q, p), 2))
print('     (p->q)&(p&~q):        ', kind(lambda p, q: imp(p, q) and p and not q, 2))
print('     (p|q)->(p&q):         ', kind(lambda p, q: imp(p or q, p and q), 2))
print('Task 2')
rule = lambda p, q: imp(p, q)
for n, f in (('converse', lambda p, q: imp(q, p)), ('inverse', lambda p, q: imp(not p, not q)), ('contrapositive', lambda p, q: imp(not q, not p))): print(f' (a) {n:15s} equivalent to the rule: {same(rule, f, 2)}')
print(' (b)', same(lambda p, q: not (p or (not p and q)), lambda p, q: not p and not q, 2), same(lambda p, q, r: imp(p, q) and imp(p, r), lambda p, q, r: imp(p, q and r), 3), same(lambda p, q: p or (not p and q), lambda p, q: p or q, 2))
old = lambda locked, snr_ok, fec_on: not (locked and (snr_ok or fec_on))
new = lambda locked, snr_ok, fec_on: not locked or (not snr_ok and not fec_on)
print('     guard: both forms equal', same(old, new, 3), 'and the receiver retrains in', sum(old(*r) for r in rows(3)), 'of 8 states')
print('Task 3')
F = lambda p, q, r: (p and q) or (not p and r)
G = lambda p, q, r: imp(p, q) and imp(q, r)
for n, f in (('F', F), ('G', G)):
    one = [i for i in range(8) if f(bool(i & 4), bool(i & 2), bool(i & 1))]
    print(f' {n} = sum{tuple(one)} = product{tuple(i for i in range(8) if i not in one)}')
print('Task 4 (rows with true premises and a false conclusion)')
print(' (a) p->q, q->r, ~r  =>  ~p :', valid([lambda p, q, r: imp(p, q), lambda p, q, r: imp(q, r), lambda p, q, r: not r], lambda p, q, r: not p, 3) or 'none, valid')
print('     p|q, p->r, q->s  =>  r|s :', valid([lambda p, q, r, s: p or q, lambda p, q, r, s: imp(p, r), lambda p, q, r, s: imp(q, s)], lambda p, q, r, s: r or s, 4) or 'none, valid')
print(' (b) p->(q&r), r->s, ~s  =>  ~p :', valid([lambda p, q, r, s: imp(p, q and r), lambda p, q, r, s: imp(r, s), lambda p, q, r, s: not s], lambda p, q, r, s: not p, 4) or 'none, valid')
print(' (c) p->q, q  =>  p :', valid([lambda p, q: imp(p, q), lambda p, q: q], lambda p, q: p, 2), 'invalid')
print('Task 5')
bad = neg = n = 0
for size in (1, 2, 3):
    D = range(size)
    for C, V, A, B in product(rows(size), repeat=4):
        n += 1
        neg += (not all(imp(C[x], V[x]) for x in D)) != any(C[x] and not V[x] for x in D)
        bad += all(imp(C[x], A[x]) for x in D) and any(B[x] and C[x] for x in D) and not any(B[x] and A[x] for x in D)
print(f' {n} interpretations with 1 to 3 sensors: negation of (i) wrong in {neg}, argument (b) wrong in {bad}')
D = (1, 2, 3)
print(' for all x there is y: x+y=4 :', all(any(x + y == 4 for y in D) for x in D))
print(' there is y for all x: x+y=4 :', any(all(x + y == 4 for x in D) for y in D))
