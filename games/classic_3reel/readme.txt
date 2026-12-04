# Classic 3-Reel

A simple medium-volatility 3-reel lines game.

* 3 reels x 3 rows, 5 paylines (top, middle, bottom, two diagonals)
* 6 paying symbols (H1-H3, L1-L3), a Wild (W) that substitutes and pays, and a Scatter (S)
* Pays are multiples of the total bet, for 3 of a kind on a line:
  W 25x, H1 10x, H2 5x, H3 3x, L1 1.5x, L2 1x, L3 0.5x
* RTP 96.5%, max win 500x, one bet mode (base)

Basegame:
A Scatter on all 3 reels triggers 10 free spins (about 1 in 100 spins).

Free spins:
A separate, wild-heavy reelstrip is used. Each Wild carries a 2x, 3x, 5x or 10x multiplier;
multipliers on the same winning line add together. 3 Scatters during free spins add 5 more spins.
The bonus pays 65x on average, and the optimizer keeps most bonus payouts in the 40x-500x range.
Free spins stop as soon as the 500x max win is reached.

Reels:
games/classic_3reel/make_reels.py regenerates reels/*.csv from the symbol counts it lists.

Run:
make run GAME=classic_3reel   (or: python games/classic_3reel/run.py from the repo root)
