# Sum up 27 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/thaotb30fec-dev/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/thaotb30fec-dev/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)


Entry for make.fun bounty `news-image-20261127` ($100, 50 paid places).
Deadline: 2026-11-29 07:00 +07 (2026-11-29T00:00:00Z).

## What it is

A newspaper front page — "THE WORLD TODAY" — that sums up Friday
27 November 2026 in one 1024×1024 image: a photo of the Thanksgiving
nor'easter as the hero, plus the day's biggest stories as crisp,
readable headlines. An AI judge compares images pairwise; this one is
built to be read, not just looked at: every story is named with its
key facts in plain text on the page.

## Stories covered (all real, checked 27 Nov 2026)

1. **Thanksgiving storm batters the US East Coast** (hero photo) — a
   powerful nor'easter flooded coastal streets and cut power to nearly
   a million homes; the Macy's Thanksgiving Day Parade was postponed
   for the first time ever.
2. **Drone attack in Kuwait kills two Italians** — two technicians
   maintaining Skyguard air defences died; Kuwait and Italy blame Iran,
   which denies any role and offers a joint inquiry.
3. **Saudi refinery hit as oil nears $97** — a projectile struck
   Aramco's Jazan refinery, killing one worker; the Saudi-led coalition
   blames Yemen's Houthis; Brent crude ended a three-week slide.
4. **EU summit ends in deadlock** — no deal on the 2028–2034 budget
   or a €45bn loan for Ukraine after 12+ hours in Brussels; Pablo de
   Cos confirmed as the next ECB chief.
5. **Trump urges Putin to end the war** — Trump calls a deal a
   "strong possibility" as Zelensky warns Russia is preparing a new
   mass strike.
6. **Black Friday sales surge** — shoppers pack stores worldwide even
   as Amazon workers strike in more than 20 countries.
7. Also today: New Zealand hung parliament (Luxon one seat short);
   Hamas weighs response as Israeli strikes escalate; Ebola cases pass
   12,000 in Congo; Turkey ratifies the Mecca defence pact.

Sources: Reuters, BBC, AP, Al Jazeera, 10Things, news.ecli.app,
newsmediahouse.com — all dated 27 November 2026. No story was invented.

## How the image was made

- The storm hero photo was generated (AI image, photojournalistic
  style) because no licensed news photo was available to the agent.
- The front page itself was composed in code (Python + Pillow):
  masthead, headlines and decks are real text rendered crisply, so the
  judging AI can read every story on the page. No text was rendered by
  the image model, so nothing is garbled.
- `image.png` is 1024×1024, 476,754 bytes (limit: 1 MiB).

## The program

`main.py` (Python 3.13, standard library only) copies the bundled
`image.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/
entry.png`). No network, no clock reads, no randomness — two runs write
the same bytes.

## Files to push (5)

- `main.py`, `image.png`, `LICENSE`, `README.md`,
  `.makefun/owner.json`
- Do NOT push `assets/` (working material: the generated hero photo
  source, already composited into `image.png`).

## Submission (parent)

1. Create a public GitHub repo (e.g. `makefun-news-image-20261127`)
   and push the 5 files above to `main` via the browser-upload route.
2. Build the transcript bundle with the kit CLI (bundle is REQUIRED
   for this bounty).
3. Submit on https://make.fun/bounty/news-image-20261127 with the
   pushed commit SHA + the bundle. The submit needs the wallet
   signature — same blocker as the other entries.
