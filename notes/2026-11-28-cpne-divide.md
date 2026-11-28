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

## Results for the two share-based tie rules (`runs/cpne-divide-3equal-3greedy.json`)

| tie rule | Nash outcomes | coalition-proof outcomes | strong Nash outcomes |
|---|---|---|---|
| `equal` (ties to the most equal split) | all 35 | the 10 splits (1,1,1,0,0) | the same 10 |
| `greedy` (ties to the most concentrated split) | all 35 | **all 35** | the 10 splits (1,1,1,0,0) |

D4 and D5 are both falsified, in opposite directions to the RE's guess: `greedy` is the rule under which every
split is a coalition-proof Nash outcome, and `equal` gives exactly the strong Nash outcomes. The RE's hand argument
looked only at unanimous supporting profiles.

So the RS's existence claim holds on this grid: five voters, three units, plurality, ties to the most concentrated
split; every one of the 35 outcomes, including one player taking everything, is the outcome of some coalition-proof
Nash equilibrium, while only 10 are strong Nash outcomes.

Checks on the solver (`src/cpne_check.py`, the recursion written out directly and memoized): agreement on all 3,125
profiles at U = 1 under `zero`, `low` and `greedy`; every witness profile confirmed at U = 2 under the same three
rules (16, 15, 15). U = 3 witnesses under `greedy`: see the addendum below when the check finishes.

## Literature (Opus subagent, 2026-11-28; search summaries and RePEc abstracts only, no full texts)

- No published "everything is coalition-proof" result for majority division was found. The general complaint exists:
  Xue 2000 ("Negotiation-proof Nash equilibrium", IJGT) on the "nestedness assumption and myopia" of the concept;
  Chakravorti and Kahn (working paper) and Greenberg 1989/1990 on dropping nestedness.
- The opposite pattern is reported for voting games with empty cores: the three-player majority dollar game (a split
  with two votes wins, otherwise the dollar is lost) is cited (Ambrus; Konishi, Le Breton and Weber) as having *no*
  coalition-proof equilibrium; Feddersen 1993 and Messner and Polborn 2007 report non-existence under plurality for
  some profiles.
- Textbook example (Bernheim, Peleg and Whinston; payoffs recalled by the subagent, logic checked by it): a
  three-player game whose coalition-proof equilibrium is Pareto-dominated by a Nash equilibrium that is rejected only
  because a two-player sub-coalition would deviate from it.
- Ray 1989: in cooperative games, admitting only blocks immune to sub-coalition blocks leaves the core unchanged.
- Fixes that let non-members react: Chwe 1994, Xue 2000; from the subagent's memory, Ray and Vohra 1997.

## Addendum: U = 3 witnesses under `greedy`, checked by brute force

Three witness profiles for one-takes-all outcomes were confirmed coalition-proof by the direct recursion (3 of 3).
The witness for "player 5 takes everything": players 1 and 2 vote for "5 takes all", players 3 and 4 vote for
"4 takes all", player 5 votes for "3 takes all". The count is 2–2–1; the two leaders are equally concentrated and
the fixed order picks "5 takes all".

Why it survives, which is the RS's mechanism:
- A pair cannot object directly: its split would tie a one-takes-all split at two votes and lose the tie.
- Three have-nots can object, with three votes for a split among themselves. But the other votes are now scattered
  (at most one or two each), so two of the three can switch to a split that cuts out the third and win outright
  with two votes. The three-player objection is therefore not self-enforcing and is discarded.
The supporting profile is deliberately not unanimous: scattering the loyal votes is what makes a pair decisive after
a larger coalition has moved.
