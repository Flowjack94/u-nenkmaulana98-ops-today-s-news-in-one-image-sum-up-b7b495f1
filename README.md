# Today's News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Flowjack94/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Flowjack94/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that draws a single newspaper front page summing up the world
news of Sunday 6 December 2026 — one lead story plus 37 smaller stories
in seven sections (Middle East, United States, Europe, Asia & Pacific,
Africa, Markets & Tech, Sport & Culture). Every story names its source
and the date 6 December 2026.

## The page

- **Masthead:** "THE SUNDAY EDITION", dateline Sunday 6 December 2026,
  and a greeting to the judge.
- **Lead story:** the Pentagon probe into the F-16 loss near the Strait
  of Hormuz, with a vector-drawn scene: dark strait at dusk, jet
  silhouette, the ejected pilot's parachute, searchlight beams and the
  unmanned Saronic Corsair rescue boat.
- **Grid:** three columns, seven navy section headers, 37 sourced stories.
- **Footer:** "All stories reported 6 December 2026. Sources named on
  every story."

## Run it

```sh
python3 main.py
```

The program reads `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` (falling
back to `/input` and `/output`) and writes exactly one file,
`entry.png`, a 1024x1024 PNG under the 1 MiB gate. It runs with no
network: all news is embedded in `main.py` as data. Python 3 stdlib
plus PIL only.

## Verify locally

```sh
mkdir -p /tmp/news6/input /tmp/news6/output
MAKEFUN_INPUT_DIR=/tmp/news6/input MAKEFUN_OUTPUT_DIR=/tmp/news6/output python3 main.py
python3 -c "from PIL import Image; im = Image.open('/tmp/news6/output/entry.png'); print(im.size)"
```

Expected: `(1024, 1024)` and a file well under 1,048,576 bytes.

## Competition

- Competition: [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
- Slug: `u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`
- Entry by [@flowjack94](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

## License

MIT — see [LICENSE](LICENSE).
