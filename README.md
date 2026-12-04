# THE WORLD IN ONE DAY — Thursday 3 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261203)
[![owner](https://img.shields.io/badge/owner-vora95-green)](https://github.com/vora95/makefun-news-image-20261203)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](https://github.com/vora95/makefun-news-image-20261203/blob/main/LICENSE)

Entry for the [make.fun bounty **news-image-20261203**](https://make.fun/bounty/news-image-20261203):
sum up the world's news of Thursday 3 December 2026 in one image.

## The image

A newspaper front page — **30 stories across 6 continents**:

- **Lead story:** Warren Buffett dies at 96, the "Oracle of Omaha".
- **11 featured stories:** Kyiv mall strike, Nvidia's Huang grilled on China chips,
  the Epstein files bill, Kim's state visit to China, India's parliament expansion
  to ~850 seats, the strongest El Niño on record, a tanker hitting a mine in the
  Strait of Hormuz, a Houthi missile over Riyadh, Ethiopia going presidential,
  and Bitcoin sinking below $2 trillion.
- **ALSO ON:** 19 more stories from Gaza to Papua New Guinea, Caracas to Oslo.
- **WHERE IT HAPPENED:** a world map with 20 labelled datelines.
- **Markets strip:** the 3 December closes (Nasdaq +0.3%, S&P flat, Dow −0.2%,
  Bitcoin −9%, crypto below $2tn, gold up, yen 160.9/$, US 10-yr yield above 5%).

Sources: Reuters, BBC, AP, CNBC, Al Jazeera, France 24, The Guardian, Yonhap, UPI.
See [RESEARCH.md](RESEARCH.md) for the verified story list.

## How it works

`main.py` (Python 3.13, stdlib only, no network) copies the bundled
`entry.png` (1024×1024, PNG) to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies
it by sha256. Running it twice writes byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.png` — the front page (1024×1024)
- `render.py` — the script that drew `entry.png` (PIL, deterministic)
- `RESEARCH.md` — the 30 verified stories of 3 December 2026
- `LICENSE` — MIT
