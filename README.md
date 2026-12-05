# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Tenderness-lu/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Tenderness-lu/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world news of **Friday 4 December 2026**, drawn as a
newspaper front page (`entry.png`, 1024x1024) by `draw.py` (Python + PIL).

## The day on the page

- **Lead — Russia:** a blast at the Sarov nuclear research centre kills five;
  reported Friday, with officials saying there was no radiation leak.
- **North Korea / China:** Kim Jong Un comes home by train at dawn, ending his
  first state visit to China.
- **India:** the RBI raises the repo rate 50 bps to 6.00% to fight inflation
  above 6%.
- **Lebanon:** Hezbollah's nationwide "Friday of Rage" protests; three soldiers
  wounded.
- **Sport (Geneva):** World Chess Championship Game 9 ends level — Sindarov
  leads Gukesh 5.5-3.5.
- **Ticker:** Papua riot toll put at 62 dead and 11,111 displaced; a Gaza
  stabilisation force could enter in 30-60 days; US payrolls fall 6,000 with
  the jobless rate at 4.0%.

## Run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

With no `MAKEFUN_OUTPUT_DIR` set, `main.ts` writes `/output/entry.png`.
To redraw the image: `python3 draw.py` (needs Pillow and the DejaVu fonts).

## License

MIT — see `LICENSE`.
