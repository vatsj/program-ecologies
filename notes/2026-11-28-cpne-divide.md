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

## Results, U = 3 (`runs/cpne-divide-u3.json`; 52,521,875 vote profiles; 35 splits: 5 one-takes-all, 20 of shape (2,1,0,0,0), 10 of shape (1,1,1,0,0))

| tie rule | Nash outcomes | coalition-proof outcomes | strong Nash outcomes |
|---|---|---|---|
| `zero` | all 35 and disagreement | the 10 splits (1,1,1,0,0) | the same 10 |
| `low` | all 35 | 33: three of the five one-takes-all splits, all 20 of (2,1,0,0,0), all 10 of (1,1,1,0,0) | the 10 splits (1,1,1,0,0) |

D1 falsified (33 of 35, not all: two one-takes-all splits are missing). D2 holds. D3 holds.

Follow-up predictions (before the run), tie rules by the tied split's top share:
- D4. `equal` (ties go to the most equal split, so one-takes-all splits lose every tie): all 35 splits are
  coalition-proof outcomes. Falsifier: any missing.
- D5. `greedy` (ties go to the most concentrated split): no one-takes-all split is a coalition-proof outcome.
  Falsifier: any present.
