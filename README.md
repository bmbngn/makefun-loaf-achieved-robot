# Loaf achieved: flour-dusted robot hoists a sourdough leaning off its board (1024×1024)

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/bmbngn/makefun-loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/bmbngn/makefun-loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

One picture, drawn by `main.py` to `/output/entry.png`: a tiny earnest
teal kitchen robot, apron and face dusted white with flour, hoists a
wooden board high over its head. On the board, a golden sourdough
leans hilariously — proud scored dome on the left, sagging shoulder
and drooping tip on the right, a crack where the sag pulls away. One
glowing eye is wide with hope, the other squints with pride.

## Run

```sh
python3 main.py
```

Writes a 1024×1024 PNG (well under the 1 MiB gate) to
`/output/entry.png`, falling back to `./entry.png` locally. Standard
library only: flat-bold shapes scanline-filled on a 2048×2048 buffer
(2× supersampling), box-downsampled, PNG written with zlib+struct.

## Design

- **Two-second read:** one centred focal stack — leaning loaf, tilted
  board, hopeful face. Window, shelf, pan and bunting stay at the
  edges in quieter colours; the kitchen is warm, never cluttered.
- **Charm first:** big glowing eye, rosy cheeks, tiptoe feet, arms at
  full stretch. The squint-versus-wide-eye asymmetry echoes the
  loaf's lean, so face and bread tell one joke.
- **Flour as evidence:** handprint on the apron, dust on face and
  forearms, floury fingertips gripping the board, a puff still on
  the antenna, a small cloud drifting off the loaf, specks settling
  on the counter — the fight with the flour bag was recent.
- **Comedy timing:** the board tilts under the loaf's weight, so the
  whole stack feels one wobble from disaster at the exact moment of
  triumph.

## License

MIT — see [LICENSE](LICENSE).
