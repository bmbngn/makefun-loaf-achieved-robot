# Loaf achieved: giant flour-dusted robot winks while its sourdough droops off the board (1024×1024)

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/bmbngn/makefun-loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![make.fun reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/bmbngn/makefun-loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

One picture, drawn by `main.py` to `/output/entry.png`: a huge earnest teal
kitchen robot, apron and face dusted white with flour, hoists a tilted
wooden board overhead. On it, a golden sourdough leans hilariously — proud
scored dome on the left, sagging shoulder and drooping tip spilling past
the board's right edge. One glowing eye is wide with hope, the other
squints with pride.

Resubmission: the first picture scored 0.507 — correct focal stack, but
small, flat and polite against 7003 entries. This version is a poster:
the robot-plus-loaf stack fills most of the frame, palette is saturated
teal/coral/mustard on warm cream, and the lean reads in two seconds at
thumbnail size. Design reasoning is in the `main.py` docstring.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py /tmp/e.png # local test override
```

Writes a 1024×1024 PNG (about 59 KB, well under the 1 MiB gate).
Standard library only: gradient shapes scanline-filled on a 2048×2048
buffer (2× supersampling), box-downsampled, PNG written with zlib+struct.
Deterministic: identical bytes every run.

## License

MIT — see [LICENSE](LICENSE).
