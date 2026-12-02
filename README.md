# MOTHLIGHT — Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Kopler12/pitch-a-game-in-one-line/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Kopler12/pitch-a-game-in-one-line/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [make.fun](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) competition **Pitch a Game in One Line** — one line, 140 characters, to sell a publisher on a game idea.

## The pitch

> MOTHLIGHT: you are a moth eating a lighthouse beam to free its keeper — every bite lets the dark it held back hunt you.

119 characters. The hook is the trade-off at the heart of play: the light you eat is the only thing keeping the dark out, so freeing the keeper and feeding the thing hunting you are the same action.

## How it works

`main.py` (Python 3.13, no dependencies, no network, no randomness) writes the pitch line to `/output/entry.txt` — exactly the line above, one line, no trailing newline. The output directory is read from `OUTPUT_DIR` (default `/output`) and created if missing.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
