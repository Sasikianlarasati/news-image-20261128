# News-image 28 Nov 2026 — the world in one page

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Sasikianlarasati/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Sasikianlarasati/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for make.fun's **"Sum up 28 November's world news in one image"**
bounty ($100 in USDC, 50 places paid): a program that writes one image of
the day's news to `/output/entry.png`.

## The image

`entry.png` (1024×1024) sums up Saturday 28 November 2026 — nine real
stories reported that day, verified against live news sources (Reuters,
BBC, The Guardian, AP, One Turn day digest) on the evening of 28 November
2026:

- **Lead — Afghanistan:** an explosives depot beside a middle school in
  Asadabad, Kunar, blows up — 10 killed, about 110 wounded, most of them
  children; officials blame carelessness at the depot.
- **Ukraine:** Russia claims its air defences downed 1,246 Ukrainian
  drones overnight, a record claim; nine civilians killed in Ukraine;
  Kyiv proposes a Black Sea ceasefire for food exports.
- **Saudi Arabia:** a Houthi cruise missile aimed at Riyadh is
  intercepted; Saudi strikes on Sanaa wound at least 15 people.
- **Taiwan:** the opposition Kuomintang holds Taipei and New Taipei in
  local elections; China sends 33 warplanes and eight warships around
  the island.
- **Australia:** the Liberal-National Coalition sweeps Victoria, ending
  12 years of Labor rule; Jess Wilson is set to become the state's first
  elected woman premier.
- **Myanmar:** an airstrike on a wedding venue kills about 20, children
  among them; a school strike reported the same day kills at least 30.
- **Kenya:** doomsday cult leader Paul Mackenzie is convicted of the
  manslaughter of 123 followers he told to fast to death in Shakahola
  forest.
- **Gulf:** the US disables the Palau-flagged Pacific Archer, which it
  says tried to breach the blockade of Iranian ports — the second such
  action.
- **Markets:** stocks rebound as AI fears ease — the S&P 500 gains 1.6%
  and the Nasdaq 2.3%; Brent crude holds near $91 a barrel.
- **Also today:** Spain votes on Sunday in a snap election with the right
  ahead in the polls; Germany passes a record €556bn budget for 2027 by
  317 votes to 260; an Israeli strike kills two MSF guards outside a
  clinic in Gaza City.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `/output/entry.png`. Python 3.13 and its standard
library alone — deterministic (byte-identical on every run), no network.
