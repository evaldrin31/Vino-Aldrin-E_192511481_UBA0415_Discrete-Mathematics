# UBA0415 – Discrete Mathematics

**Vino Aldrin E** · Reg. No. 192511481 · B.Tech Computer Science and Engineering
SIMATS School of Engineering, Chennai · Slot C · Faculty: Amirtha Rani Jagulin S

| Session | Folder | Files |
|---|---|---|
| Sessions 3 and 4 | [Assignment-1](Assignment-1) | [Assignment 1, CO1, Tasks 1 to 5](Assignment-1/Assignment-1-CO1-Tasks-1-to-5.pdf) |
| Session 3 | [Session-3/Before-Class](Session-3/Before-Class) | [Equivalences](Session-3/Before-Class/Equivalences.pdf), [Proving Equivalences](Session-3/Before-Class/Material-Proving-Equivalences.pdf) |
| Session 3 | [Session-3/In-Class](Session-3/In-Class) | [Discussion: Equivalences](Session-3/In-Class/Discussion-Equivalences.pdf) |
| Session 4 | [Session-4/Before-Class](Session-4/Before-Class) | [Implications](Session-4/Before-Class/Implications.pdf), [Converse and Contrapositive](Session-4/Before-Class/Material-Converse-and-Contrapositive.pdf) |
| Session 4 | [Session-4/In-Class](Session-4/In-Class) | [Discussion: Implications](Session-4/In-Class/Discussion-Implications.pdf) |

## Assignment 1 (CO1), 50 marks

| Task | Topic | Result |
|---|---|---|
| 1 | Propositions, truth tables | s → (p ∧ q), ¬r → ¬s, q ∧ ¬r; tautology, contradiction, contingency |
| 2 | Conditionals, laws of logic | only the contrapositive is equivalent; guard: `if (not locked) or (not snr_ok and not fec_on): retrain()` |
| 3 | PDNF and PCNF | F = Σ(1, 3, 6, 7) = Π(0, 2, 4, 5); G = Σ(0, 1, 3, 7) = Π(2, 4, 5, 6) |
| 4 | Rules of inference | antenna argument valid, indirect proof of ¬p, clock argument invalid (affirming the consequent) |
| 5 | Predicates and quantifiers | derivation with ES, US and EG; ∀x ∃y (x + y = 4) true, ∃y ∀x (x + y = 4) false on {1, 2, 3} |

`check.py` checks these results with truth tables and small domains, `output.txt` is its output:

    cd Assignment-1
    python3 check.py
