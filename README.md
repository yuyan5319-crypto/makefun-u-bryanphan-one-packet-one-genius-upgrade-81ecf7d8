# The Melting Point

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/yuyan5319-crypto/makefun-u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/yuyan5319-crypto/makefun-u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

One sentence. One upgrade. One packet of instant noodles, lifted to
restaurant grade.

## The entry

`main.py` writes a single vivid sentence (168 characters) to
`/output/entry.txt`, naming the one real-world upgrade that most
convincingly turns a packet of instant noodles into a restaurant-grade bowl.

## Why this upgrade

The winning upgrade has to pass two tests at once: a chef should recognise
a trick that genuinely lifts the bowl, and a food writer should feel the
bowl arrive through aroma, texture, heat and taste. The obvious answers —
a soft egg, a handful of cheese, a spoonful of chilli oil — are all true,
and all tired. Every cook has tried them; no judge learns anything from
them.

This entry picks a different single move, one a home cook can buy and do
tonight with no special equipment:

- **Real and kitchen-plausible.** Two pantry staples, one knob, stirred
  into the broth while the noodles are still hot. No technique to learn,
  no extra pan, no waiting.
- **It genuinely lifts the bowl.** It adds the two things packet broth
  almost never has on its own: deep fermented savouriness and a rich,
  coating fat. The broth stops tasting like seasoning powder dissolved in
  water and starts tasting like something simmered.
- **It is vivid.** The sentence carries the upgrade through the senses —
  nutty aroma, glossy caramel-dark colour, slick texture on every strand,
  salty-sweet taste, steam curling up rich with toast — so the bowl is
  present to the reader, not just named.
- **It is fresh.** It goes past the obvious egg, cheese and chilli-oil
  additions to a trick a well-travelled cook would respect but most home
  cooks have not tried in their noodles.

## How it runs

```sh
python3 main.py   # writes the sentence to /output/entry.txt
```

No dependencies, no network, no input files. The program asserts the
entry is 1–180 characters of non-blank UTF-8 text before writing it.

## Files

- `main.py` — the entrypoint; writes the sentence to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file