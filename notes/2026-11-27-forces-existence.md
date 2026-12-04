# Existence of the leader-value core in terms of "forces" (2026-11-27)

Influence function (the RE's proposal): after a commitment a_S the followers' profiles are linked by strictly
improving moves of follower coalitions; a *sink* is a minimal nonempty set closed under those moves; S forces
a_S × K for each sink K (and supersets). A strong Nash profile of the followers' game is a one-point sink.
Core: x is dominated if some S forces a set every outcome of which every member of S strictly prefers to x.

Claims to check on random games (`src/lvc_forces.py`), written before the run:
- C1 (two players): the core is nonempty iff some outcome gives each player at least the best payoff it can force.
  Falsifier: one game where the two disagree.
- C2 (Scarf): if the forcing powers are balanced, the core is nonempty. Falsifier: one balanced game with an empty
  core.
- C3: the converse of C2 fails for three players (some nonempty cores are unbalanced). Falsifier: none in 20,000.
- C4: with three players, a commitment that leaves the followers without a strong Nash profile is common (more than
  5% of games have one). Falsifier: under 5%.

## Results (`runs/lvc-forces.json`; payoffs uniform at random, seed 20261127)

| players × actions | games | core nonempty | balanced | balanced, core empty | nonempty, unbalanced | games with a commitment leaving no follower strong Nash profile |
|---|---|---|---|---|---|---|
| 2 × 3 | 20,000 | 16,376 | 16,376 | 0 | 0 | 0 |
| 3 × 2 | 20,000 | 16,067 | 5,006 | 0 | 11,061 | 13,320 |
| 3 × 3 | 2,000 | 1,522 | 370 | 0 | 1,152 | 1,908 |

C1 holds (the two conditions agree in all 20,000 two-player games). C2 holds (no balanced game with an empty core).
C3 holds: balancedness catches 31% (3 × 2) and 24% (3 × 3) of the nonempty cores. C4 holds: 67% and 95% of
three-player games have a commitment after which the followers have no strong Nash profile (5.8% and 7.3% of all
commitments).

## Addendum: who picks the followers' reply (RS, 2026-11-27: the equilibrium does, not the leader)

If the equilibrium's response map picks the sink, an outcome x survives a commitment unless every sink is strictly
better for every member of the leading coalition. That is the same as: S forces only the *union* of the sinks after
its commitment. `python3 src/lvc_forces.py compare` (`runs/lvc-forces-who-picks.json`, seed 20261128):

| players × actions | games | core nonempty, leader picks | core nonempty, equilibrium picks | games where they differ | balanced with empty core (equilibrium picks) |
|---|---|---|---|---|---|
| 2 × 3 | 5,000 | 4,073 | 4,073 | 0 | 0 |
| 3 × 2 | 20,000 | 16,050 | 16,460 | 410 | 0 |
| 3 × 3 | 2,000 | 1,578 | 1,640 | 62 | 0 |

With two players and generic payoffs the follower's best reply is unique, so nothing changes. P15 holds under either
rule with "forces" read accordingly; (b)'s v_i becomes the leader's payoff at the worst of the follower's best
replies when there are ties.

## Recursive version (RS, 2026-11-29): the followers play the leader-value core of the game with the commitment hard-coded

Definition. L(G) for a finite game G: the outcomes x such that for no coalition S and joint action a_S is
L(G with a_S fixed) nonempty with every outcome in it strictly better than x for all of S. With no players left,
L is the single empty profile, so the grand coalition blocks x iff some outcome is strictly better for all. The
recursion is on the number of free players and names no particular equilibrium. A commitment after which the
followers' L is empty forces nothing (convention).

Predictions before the comparison (`src/lvc_recursive.py`):
- R1. Two players: L equals the sink version (equilibrium picks) in every random game. Falsifier: one difference.
- R2. Three players: L is nonempty at least as often as the sink version. Falsifier: a lower rate.
- R3. Three players: a commitment that leaves the followers with an empty L occurs in more than 5% of games.
  Falsifier: under 5%.

Results (`runs/lvc-recursive.json`, seed 20261129; the script's save path failed on the first run and the printed
numbers were written to the file by hand):

| players × actions | games | recursive core nonempty | sink version nonempty | same verdict on emptiness | games with a commitment leaving the followers' core empty |
|---|---|---|---|---|---|
| 2 × 3 | 5,000 | 4,108 | 4,108 | 5,000 | 0 |
| 3 × 2 | 20,000 | 16,188 (81%) | 16,578 (83%) | 18,596 (93%) | 9,007 (45%) |
| 3 × 3 | 2,000 | 1,547 (77%) | 1,627 (81%) | 1,776 (89%) | 1,613 (81%) |
| 4 × 2 | 2,000 | 1,522 (76%) | not run | | 1,902 (95%) |

R1 holds. R2 falsified: the recursive core is nonempty slightly less often than the sink version (the two differ in
both directions, in 7–11% of games). R3 holds: empty follower cores are common, so the convention for them matters.

## The empty-core convention matters: a three-player example (2026-11-29)

Player 1 chooses Stay or Go. Stay pays (1, 3, 3) whatever players 2 and 3 do. After Go, player 1 gets 10 and
players 2 and 3 play battle of the sexes: (A,A) pays them (2,1), (B,B) pays (1,2), a mismatch (0,0).
Battle of the sexes has an empty leader-value core (each wants to lead). So:
- under "a commitment that leaves the followers' core empty forces nothing", player 1's Go is not an objection and
  the recursive core is the four Stay outcomes, although Go is better for player 1 against every reply (an α-block);
- the sink version has an empty core (computed): Go is an objection to Stay, and the Go outcomes are blocked by
  players 2 and 3 in turn.
So with the "forces nothing" convention the recursive core is not contained in the α-core. A fallback is needed when
the followers' core is empty: all replies (then α-blocks always count), or the followers' sinks.
The large number game does not serve as the gadget: its leader-value core is everything, not empty.

## With transfers (RS's question, 2026-11-29)

Transferable version (`src/lvc_tu.py`): a coalition's worth v(S) is the best total payoff it can secure by a
commitment, counting the worst total over the followers' minimal sinks, where follower coalitions move when their
*total* rises (they can share it); v(N) is the best total. The core is nonempty iff the Bondareva–Shapley
inequalities hold (two players: v1 + v2 ≤ v(N); three: the singleton partition, each one-against-two partition, and
half the sum of the pairs).
Predictions before the run:
- T1. Two players: the transferable core is nonempty whenever the non-transferable one is. Falsifier: a game with
  the latter nonempty and the former empty.
- T2. Three players: the transferable core is nonempty more often than the non-transferable one, but not always.
  Falsifier: a lower rate, or 100%.
- T3. Battle of the sexes stays empty with transfers. Falsifier: nonempty.

Results (`runs/lvc-tu.json`, seed 20261130):

| players × actions | games | nonempty with transfers | nonempty without | without only | with only |
|---|---|---|---|---|---|
| 2 × 3 | 5,000 | 4,235 (85%) | 4,090 (82%) | 0 | 145 |
| 3 × 2 | 20,000 | 13,637 (68%) | 16,437 (82%) | 3,476 | 676 |
| 3 × 3 | 2,000 | 1,370 (69%) | 1,640 (82%) | 337 | 67 |

T1 holds. T3 holds (battle of the sexes: 2 + 2 > 3). T2 falsified: with three players transfers make the core
nonempty *less* often on random games. Transfers enlarge what the grand coalition can deliver, but they also let a
blocking coalition object whenever its total rises, without needing every member to gain at an actual outcome.
Contrast: in the structured families of RESULTS "The leader-value core: where it exists" (Cournot, public goods)
transfers removed most emptiness (Cournot: 82–94% empty without, 0–5% with).

## Is the recursive core necessary for an equilibrium to exist? (RS's question, 2026-11-29)

Leader-value equilibrium (the RS's doc): a response map ρ sending every subprofile q to a full profile extending
it, *consistent* (q ⊆ p ⊆ ρ(q) implies ρ(p) = ρ(q)) and *rational after every commitment* (for no q, coalition S of
q's blank players and actions a does every member of S strictly prefer ρ(q + a) to ρ(q)).
Claims, written before the check (`src/lve_exact.py`, three players, two actions, exhaustive search over ρ):
- N1. If an equilibrium exists then the recursive core L(G) is nonempty and so is L of every subgame with a
  coalition's actions fixed. Falsifier: a game with an equilibrium and an empty L somewhere.
- N2. Those two conditions are not sufficient: the realized x must also lie in L of each subgame obtained by fixing
  part of x. Falsifier: no game where N1's conditions hold and no equilibrium exists.
- N3. With three players and generic payoffs, an equilibrium exists iff every two-player subgame has a nonempty L
  and some x in L(G) lies in L(G with x_i fixed) for each player i. Falsifier: one game where the two disagree.

Results (`runs/lve-exact.json`, `runs/lve-recursive-check.json`; 4,000 random games each, three players, two actions):

| | games |
|---|---|
| an equilibrium (response map) exists, by exhaustive search | 542 (13.6%) |
| recursive core L(G) nonempty | 3,243 (81%) |
| L nonempty in every subgame | 2,060 (52%) |
| both of the last two | 1,909, of which 1,367 have no equilibrium |
| equilibrium exists but L(G) empty, or some subgame's L empty | 0 |

N1 holds (the conditions are necessary). N2 holds (they are far from sufficient). N3 falsified: the RE's
characterization held in 1,075 games against 542 with an equilibrium.

What was missing: **an equilibrium outcome must be a Nash equilibrium of the game.** Consistency says that once
everyone but player i has played their part of x, the response is still x; rationality after that commitment says
player i cannot gain by changing action with nobody left to respond. More generally x restricted must be an
equilibrium outcome of every subgame obtained by fixing part of x. The exact recursion (matches exhaustive search in
4,000 of 4,000 fresh games; every equilibrium outcome found is a Nash equilibrium):
E(G) = outcomes x such that (i) E of every subgame fixing a coalition's actions is nonempty; (ii) x restricted is in
E(G with x_S fixed) for every proper nonempty S; (iii) for every S and a_S some y in E(G with a_S fixed) is not
strictly preferred to x by all of S; (iv) nothing is strictly better for everyone.
So the doc's equilibrium is much stronger than the leader-value core computed so far (L, or the sink version): the
entrant–incumbent status quo is in L and is not an equilibrium outcome, since it is not a Nash equilibrium.

## The object the RS means (2026-11-29): the leader-value core is not required to be Nash

RS: "I mean the former, the LVC isn't always Nash." So only deviations are commitments; players who play their part
of the plan remain free to respond. Clean statement (recursive, no response map on subprofiles):
x is in the core of G iff for no coalition S and joint action a_S ≠ x_S is the core of G with a_S fixed nonempty and
strictly better than x, throughout, for every member of S. This is L with the "commit to your own part of the plan"
objections (a_S = x_S) removed. A response map indexed by subprofiles cannot express it, because the right response
depends on who deviated, not only on which actions are filled in.
Comparison on 20,000 random three-player, two-action games (`runs/lvc-deviations-only.json`, seed 20261203):

| object | nonempty |
|---|---|
| L (all commitments count, empty subgame core forces nothing) | 16,104 (80.5%) |
| deviations only, empty subgame core forces nothing | 16,150 (80.8%); the same set as L in 19,795 games, strictly larger in 205 |
| deviations only, every deviation's subgame core required nonempty | 12,064 (60.3%) |

In 6,747 games (34%) the deviations-only core is nonempty and contains no Nash equilibrium.

## The response map with "deviation = disagreeing with a supercoalition" (RS, 2026-11-29)

The RS's objection to "the response map cannot express this": the responder is always the whole set of blank
players, and a filled-in action is a deviation exactly when it disagrees with what a larger group's response
assigned. In terms of the response map ρ: a subprofile q is *inherited* if for some nonempty set D of its players,
q restricted to D is what ρ assigns D in response to q without D; otherwise q is a *deviation*.
Definition under test (`src/lve_deviation_map.py`): ρ consistent (q ⊆ p ⊆ ρ(q) implies ρ(p) = ρ(q)), and rational at
∅ and at every deviation q: for no coalition S of q's blank players and actions a_S ≠ ρ(q) on S does every member of
S strictly prefer ρ(q + a_S) to ρ(q).
Claims before the check (three players, two actions, exhaustive search):
- M1. Outcomes of such maps need not be Nash equilibria. Falsifier: every realized outcome is Nash.
- M2. Every realized outcome lies in the deviations-only recursive core. Falsifier: one outside it.
- M3. The converse fails in some games, because one response must serve every order in which the same actions
  could have been filled in. Falsifier: equality of the two sets in all games where every subgame core is nonempty.

Results (`runs/lve-deviation-map.json`, 3,000 random games, three players, two actions, seed 20261204):

| | games |
|---|---|
| a response map of this kind exists | 1,637 (55%) |
| recursive deviations-only core nonempty, every deviation's subgame core required nonempty | 1,804 (60%) |
| the same with "empty forces nothing" | 2,418 (81%) |
| the map's outcomes equal the first recursive core | 2,624 (87.5%) |
| strictly fewer outcomes than it / some outcome outside it | 311 / 65 |
| some realized outcome is not a Nash equilibrium | 735 |

M1 holds. M2 falsified: in 17 games a realized outcome lies outside even the permissive recursive core. M3 holds.
The RE's claim that the response map cannot express the object was wrong: with "inherited" defined through the
map itself it does, and its outcomes need not be Nash. It is not identical to the recursive core: one response has
to serve every order in which the same actions could have been filled in (fewer outcomes, 311 games), and nodes
that count as inherited are exempt from the rationality test (more outcomes, 65 games).

## Who is committed in a joint deviation (2026-12-04)

Correction to my chat statement of 2026-11-29 ("only those who change count as deviators"). `src/lve_deviation_map.py`
lets a coalition commit any joint action other than its exact plan, so members who keep their planned action are
committed too, as long as one member changes. This is needed for "no LVE outcome is strictly Pareto-dominated":
with player 1 in {a, b}, player 2 in {x, z} and payoffs (a,x) = (1,1), (b,x) = (2,2), (b,z) = (0,3), (a,z) = (1,0),
the reading where only changers commit keeps (a,x) (player 1's move to b is answered by z, and the pair cannot
commit to (b,x) because player 2 does not change), though (b,x) is strictly better for both. The solver returns
(b,x) alone. Consequence: no reply is strictly worse for every responder (hence for everyone) than another joint
action against the committed actions.
