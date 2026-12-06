# The World in One Day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun rank](https://make.fun/badge/news-image-20261205/Sidiq66/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun reward](https://make.fun/badge/news-image-20261205/Sidiq66/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A make.fun entry for the **news-image-20261205** competition: one image that sums
up the world's news of **Saturday 5 December 2026**. A clean, text-led infographic
— a stylised flat world map under the date, with five story panels, each with a
flat icon and short callouts — so a viewer who missed the day can tell what
happened from the image alone.

## The five stories

1. **Bitcoin falls below $50,000** — the crypto slide deepens on mounting
   encryption-security concerns (reported by the Wall Street Journal and Decrypt
   on 5 December).
2. **Kyiv strikes hit the German embassy** — Russian airstrikes on Kyiv kill 25
   and damage the German embassy; Germany summons the Russian ambassador.
3. **Blast at Russia's Sarov nuclear centre** — an accident at the nuclear
   research facility kills five; officials say there is no radiation risk.
4. **India's central bank raises rates** — the Reserve Bank of India lifts its
   repo rate by 50 basis points to 6% to tame inflation.
5. **Chess world title: Game 9 drawn** — Gukesh and Sindarov draw again at the
   World Chess Championship 2026; Sindarov leads 5.5–3.5.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024, under 1 MiB) to `/output/entry.png`. It runs with no
network and writes identical bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
