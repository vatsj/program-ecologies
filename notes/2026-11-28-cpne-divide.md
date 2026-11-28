# Coalition-proof Nash in five-voter divide-the-dollar (2026-11-28)

The RS's conjecture: with five players voting on a split and the modal split taken, every outcome is a
coalition-proof Nash outcome, because two-player sub-coalitions undermine the three-player coalitions that would
object. Check: exact enumeration on a grid of U units (`src/cpne_divide.py`), two tie rules: `zero` (a tie pays
nobody) and `low` (the first tied split in a fixed order wins). Coalition-proof Nash by the Bernheim–Peleg–Whinston
recursion; strong Nash and Nash for comparison.

U = 2 is too coarse to say anything (three players cannot all gain from two units): every split is a Nash, a
coalition-proof and a strong Nash outcome under both tie rules.

Predictions for U = 3 (the RE's, before the run):
- D1. Under `low`, every one of the 35 splits is a coalition-proof Nash outcome. Falsifier: any split missing.
- D2. Under `zero`, the splits giving everything to one player are not coalition-proof Nash outcomes.
  Falsifier: any of the five present.
- D3. Under both rules the strong Nash outcomes are a proper subset of the coalition-proof ones, and exclude the
  one-player-takes-all splits. Falsifier: equality, or a one-player split among the strong Nash outcomes.
