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
