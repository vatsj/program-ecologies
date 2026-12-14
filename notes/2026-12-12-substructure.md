# Off-path substructure: the doubled prisoner's dilemma (2026-12-12)

RS's question: two prisoner's dilemmas played at once, four actions each (CC, CD, DC, DD), payoffs added
(T, R, P, S = 5, 3, 1, 0). He wants an equilibrium that answers a defection in one game in kind and leaves the
other game alone, and proposes a refinement in which the response function is a list of backup plans: in a subgame
with some actions banned, play the first plan on the list that uses no banned action. `src/lve_double_pd.py`.

1. Plain LVE (a deviation commits one whole action). The lone responder best-responds, so the reply to every
   deviation is DD; "in kind" is not available. On-path outcomes are those that are weakly efficient and give each
   player its leader value 2: (6,6), and the extortion outcomes (8,3) and (3,8), where one player defects in one
   game and holds the other game hostage.
2. A single list cannot be rational in every restricted game. With player 1 pinned to CD the only rational reply is
   (CD, DD); with both players' second-game cooperation banned the only LVE is (CD, CD); both profiles lie in both
   restricted games, so the two choices contradict any one ordering. The cause is the one behind the failure of
   independence of irrelevant alternatives (P5 remark): removing a player's actions removes its threats.
3. Partial commitments (a deviation commits a subset of one's own actions; replies are the equilibria of the
   restricted game, as a set, with cautious objections and "nothing is narrowed" when empty). The doubled game has
   the single outcome (6,6). The victim of extortion bans its own second-game cooperation; the restricted game's
   only equilibrium is (5,5), which it prefers to 3. From (6,6) the same ban also yields (5,5), which is worse.
   Restricted games: player 2 bans second-game C: (DC, CD) = (5,5); both ban it: (CD, CD) = (4,4).
Not proved; one game, one payoff vector. Product structure is not in the definition: it shows up through which
subsets are worth committing to.

## RS's "LV bargaining notion" (handwritten note, 2026-12-12)

RS, on the doubled game: in his response-function definition the latest deviator leads (a commitment does not pin
a player once someone else deviates), so answering in kind is an LVE reply, though not the only one. His note,
transcribed: "Given game G with n players, fix a probability measure μ over [n]. Def: an LVE is μ-stable if no
coalition can strongly improve their payoff in the following: fixing some large N (→ ∞), assign each coalition
⌊Nμ⌋ 'lots', sorted into some random order. Then a ← ∅; for each lot in the sorted list, the specified coalition
responds to a, and the resulting profile → a. HOPE: all LVE are μ-stable for all μ with full support." Purpose
(RS): it manifests the response functions in payoff profiles and gives bargaining where the LVC is empty.
Open in the note as written (RE): whether μ is over players or coalitions; whether the payoff is the final
profile or the long-run distribution; what a deviation is (a different response function throughout?).

RS's answers (2026-12-12): μ is over coalitions (single players also worth studying); the payoff is the final
profile, which does not unravel because a response function cannot know it moves last; stable means no coalition
strictly improves all its members by changing its own response function, one function at a time.
RE's check (`src/lots_pd.py`), one prisoner's dilemma, plan CC, singles answering in kind, the pair's turn playing
the plan (the pair responds to nobody, so its response is a constant). Player 1 switches to "always defect". The
final profile is distributed as the chain's stationary law: π(CC) = p12/(p1+p12), π(DC) = π(CC)·p1/(p2+p12),
π(DD) = π(DC)·p2/p12, and the deviation pays iff π(DC) > π(DD), i.e. iff p12 > p2. So mutual cooperation is
μ-stable iff the pair's share of turns is at most each single player's: the hope fails for full-support μ that
weights the grand coalition above a single player, and holds here when single players get the turns. The pair's
turn is a reset to the plan (forgiveness), and frequent resets make punishment too short.

Single-player turns (RS, 2026-12-12: coalitions must still be able to deviate together, or mutual defection in
the prisoner's dilemma stands). RE's proposal: separate who gets turns (single players, by μ) from who may rewrite
responses (any coalition, changing all its members' functions at once; stable = no coalition strictly gains for
all members), i.e. strong Nash over response functions. In the prisoner's dilemma: all-defect is left by the pair
rewriting both functions to "open with C, answer in kind"; cooperation with in-kind replies is stable for every μ
(always-defect ends at DD = 1; "answer with the opposite" cycles CC, DC, DD, CD and pays 2 + p1/2 ≤ 2.5; no pair
rewrite pays both more than 3 since T + S < 2R). Hand calculation, not run.

Battle of the Sexes under single-player turns (`src/lots_bos.py`; payoffs 2 and 1 for the favourite and the
other's favourite, 0 on a mismatch). "Open with my favourite, then match" on both sides gives the first mover's
favourite, payoffs (2 p1 + p2, p1 + 2 p2); it is not stable, since a player who rewrites to "always my favourite"
wins for sure. The stable profiles (no single or joint rewrite strictly gains) all pay (2,1) or (1,2), for every
μ tried: one side stubborn, the other matching. So μ does not select here; the notion returns the game's two pure
equilibria.

RS (2026-12-12): the Battle of the Sexes result is that μ does not matter, which is the hope's content (LVE stable
for all full-support μ). Test on 3,000 random two-player 2x2 games (`src/lots_hope.py`, `runs/lots-hope.json`;
single-player turns, coalitional rewrites, μ = 0.2, 0.5, 0.8 for player 1; LVE outcomes by P15(b), i.e. with
permanent commitments, not RS's latest-deviator-leads definition, which is not yet written down): of 2,967 LVE
outcomes, 2,343 (79%) are the sure outcome of a stable profile at all three μ, 378 at some but not all, 246 at
none; the stable set is the same at the three μ in 2,322 games (77%) and nonempty at all three in 2,865.
Mechanism of failure, e.g. payoffs (0,0) = (2,4), (0,1) = (4,3), (1,0) = (3,1), (1,1) = (1,2), LVE (0,0): player 1
is deterred from action 1 only if it stays there to be punished at (1,1); in the lots process it moves on to
(0,1), and play cycles (0,0), (1,0), (1,1), (0,1) with player 1 averaging 2.5 > 2 at equal turns. Time shares in
such cycles are where μ enters.

Split of the hope test by whether the LVE outcome is a Nash equilibrium of the base game (same 3,000 games):
Nash: 2,194 outcomes, 2,109 (96%) stable at all three μ, 41 at none; not Nash: 773 outcomes, 234 (30%) stable at
all three, 205 at none. So "commitment of the deviator" is most of the dividing line, not all of it.

## Bans and dominance (RS, 2026-12-12: "commit against an action" resembles IEWDS)

RE's schema: a notion is fixed by (i) what the others do after a player or coalition bans some of its own actions
and (ii) whether the ban must pay against a given profile or against every profile.
  others stay put, against a given x: (strong) Nash; others stay put, against every profile: dominance, whose
  iteration is IESDS / IEWDS; others re-equilibrate in the restricted game, against a given x: the LVE with
  commitments to subsets; others re-equilibrate, against every profile: an iterated elimination by commitment
  (not yet defined or run).
Analogy proposed for the hope: turn order in the lots process ~ order of elimination; "stable for every μ" ~
"survives every order". On the dominance side the true statement is that strict Nash equilibria survive every
order of IEWDS (non-strict ones can be deleted, depending on order). Obstacle on our side: an LVE of a game need
not be an LVE of the game after another player's ban is carried out, because in the reduced game a player objects
alone where in the full game the objection needed the banner's consent as well (the IIA failure again).

## IECDS (RS, 2026-12-14): the bottom-right cell

RS's definition: IESDS augmented by "a player eliminates a strategy if the subgame that leaves is IECDS-solvable
to something good for that player"; claimed necessary, not obviously sufficient; claimed one strategy at a time is
enough, via two decompositions: (1) committing to a dominant strategy = eliminating everything it dominates;
(2) a coalition committing to a strict Pareto improvement = each member committing in turn.
RE's notes (hand-worked on the prisoner's dilemma, Battle of the Sexes, stag hunt; nothing run):
- Augmenting IESDS removes cooperation: C is strictly dominated in the prisoner's dilemma, so the dominance step
  alone solves the game to DD. Dominance is an "others stay put" test. The commitment rule already gives best
  replies once only one player has choices left, so dropping the dominance step loses nothing there.
- "Solvable to" needs a quantifier: Battle of the Sexes solves to (A,A) if player 1 eliminates first and to (B,B)
  if player 2 does. Cautious reading: good under every way the subgame can resolve.
- "Good" needs a benchmark. "Better than every profile that uses the eliminated strategy" leaves the prisoner's
  dilemma unsolved even for the pair, since (D,C) beats (C,C) for player 1. Comparing with what the game would
  otherwise resolve to makes the definition circular at a given game (a fixed point, not a recursion).
- (1) holds, and more generally a single player's commitment to one action is a sequence of single eliminations,
  provided nobody else may eliminate in between. (2) fails in the prisoner's dilemma: once player 1 has given up
  D, player 2's best elimination is C. It holds where each step is self-enforcing (stag hunt). So coalitions need
  simultaneous eliminations.
