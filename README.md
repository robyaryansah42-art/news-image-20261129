# THE WORLD TODAY — Sunday, 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/robyaryansah42-art/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/robyaryansah42-art/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image summing up the world's news of **Sunday, 29 November 2026** — a
newspaper front page, drawn from scratch with Pillow. Entry for the
[make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129)
($100, 50 paid places).

![THE WORLD TODAY — front page for 29 November 2026](entry.png)

## The day's stories

- **Spain votes in a snap election** — all 350 Congress seats; polls put the
  People's Party first (~31%), the Socialists ~29%, Vox ~18%. A PP–Vox
  majority would end eight years of Pedro Sánchez's rule.
- **Taiwan: KMT wins, nuclear yes** — the opposition KMT took 11 of 22 mayor
  and county posts; voters backed nuclear power, 62% yes (7.43m to 4.56m).
- **Tankers hit by mines** — two tankers exploded and caught fire after
  hitting mines near Khasab, in the Strait of Hormuz.
- **School blast kills 10** — an explosion at a mining-explosives depot beside
  a school in Asadabad, Kunar, Afghanistan, killed 10 and wounded 110,
  most of them children.
- **Airstrikes kill about 60 in 3 days** — in Myanmar, including 21 at a
  wedding venue in Moe Bye, five of them children.
- **Davis Cup: Spain into the final, 2-0** — Alcaraz beat Fery 6-2, 6-1;
  Jodar beat Norrie 6-2, 7-5.
- **Black Friday: $13.1bn online** — US online spending rose 11% to a record
  high (Adobe); the 100th Macy's parade stepped off a day late after a storm.

Sources: Reuters, BBC, AP, The Hindu, El País.

## How it is built

- `draw_frontpage.py` — draws the whole front page (masthead, stories,
  illustrations) with Pillow primitives. No photos, no downloaded art, no
  system date: re-running it produces byte-identical output.
- `main.ts` — the entry program (Node 22, standard library only). It copies
  `entry.png` to `/output/entry.png` and reports any gate limit the picture
  breaks.

Run it locally:

```sh
python3 draw_frontpage.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
