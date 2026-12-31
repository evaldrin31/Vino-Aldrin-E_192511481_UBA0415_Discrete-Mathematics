# UBA0415 – Discrete Mathematics

**Vino Aldrin E** · Reg. No. 192511481 · B.Tech Computer Science and Engineering
SIMATS School of Engineering, Chennai · Slot C · Faculty: Amirtha Rani Jagulin S

| Session | Folder | Files |
|---|---|---|
| Session 1 | [Session-1/Before-Class](Session-1/Before-Class) | [Propositions and Connectives](Session-1/Before-Class/Note-Propositions-and-Connectives.pdf), [Sentences to Symbols](Session-1/Before-Class/Note-Sentences-to-Symbols.pdf) |
| Session 1 | [Session-1/In-Class](Session-1/In-Class) | [Discussion: Propositions](Session-1/In-Class/Discussion-Propositions.pdf) |
| Session 2 | [Session-2/Before-Class](Session-2/Before-Class) | [Truth Tables](Session-2/Before-Class/Note-Truth-Tables.pdf), [Tautology and Contradiction](Session-2/Before-Class/Note-Tautology-and-Contradiction.pdf) |
| Session 2 | [Session-2/In-Class](Session-2/In-Class) | [Discussion: Truth Tables](Session-2/In-Class/Discussion-Truth-Tables.pdf) |
| Session 3 | [Session-3/Before-Class](Session-3/Before-Class) | [Equivalences](Session-3/Before-Class/Equivalences.pdf), [Proving Equivalences](Session-3/Before-Class/Material-Proving-Equivalences.pdf) |
| Session 3 | [Session-3/In-Class](Session-3/In-Class) | [Discussion: Equivalences](Session-3/In-Class/Discussion-Equivalences.pdf) |
| Session 4 | [Session-4/Before-Class](Session-4/Before-Class) | [Implications](Session-4/Before-Class/Implications.pdf), [Converse and Contrapositive](Session-4/Before-Class/Material-Converse-and-Contrapositive.pdf) |
| Session 4 | [Session-4/In-Class](Session-4/In-Class) | [Discussion: Implications](Session-4/In-Class/Discussion-Implications.pdf) |
| Session 5 | [Session-5/Before-Class](Session-5/Before-Class) | [PCNF and PDNF](Session-5/Before-Class/PCNF-and-PDNF.pdf) |
| Session 5 | [Session-5/After-Class](Session-5/After-Class) | [Assignment 2, CO1, Task 2, and practice on PDNF and PCNF](Session-5/After-Class/Assignment-2-CO1-Task-2.pdf) |
| Session 6 | [Session-6/Before-Class](Session-6/Before-Class) | [Predicates: the basic idea](Session-6/Before-Class/Note-Predicate.pdf), [Working with predicates](Session-6/Before-Class/Predicates.pdf) |
| Sessions 5 and 6 | [Session-5/In-Class](Session-5/In-Class) | [Class notes: equivalences, PDNF and PCNF](Session-5/In-Class/Class-Notes-Sessions-5-and-6.pdf) |
| Session 7 | [Session-7/Before-Class](Session-7/Before-Class) | [Unit 1 revision sheet](Session-7/Before-Class/Unit-1-Revision-Sheet.pdf) |
| Session 7 | [Session-7/After-Class](Session-7/After-Class) | [Assignment 3, CO1, Task 3](Session-7/After-Class/Assignment-3-CO1-Task-3.pdf), [check program](Session-7/After-Class/check_task3.py) |
| Session 8 | [Session-8/Before-Class](Session-8/Before-Class) | [Quantifiers](Session-8/Before-Class/Quantifiers.pdf) |
| Sessions 3 and 4 | [Assignment-1](Assignment-1) | [Assignment 1, CO1, Tasks 1 to 5](Assignment-1/Assignment-1-CO1-Tasks-1-to-5.pdf) |

Session dates: 1 and 2 on 22-12-2026, 3 and 4 on 24-12-2026, 5 and 6 on 29-12-2026.

The in-class files and Assignment 1 also contain photos of my handwritten class notes.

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
