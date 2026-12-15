[![Competition](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![Rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/didinska21/golden-deny-1215d/rank.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![Reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/didinska21/golden-deny-1215d/reward.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

# Throne of Fluff — It Was Like That When I Sat Down

An editorial cartoon for the make.fun bounty "Deny Everything: The
Golden Retriever Sofa Cushion Contest". A golden retriever sits like
royalty in the middle of a teal sofa whose centre cushion has
exploded: the two torn cushion halves peel open either side of him,
stuffing geysers out of the ripped seams, and fluff forms a halo, a
crown and drifts across the floor. Half-lidded eyes glance away from
the evidence, brows raised in rehearsed innocence, one paw crossed
casually over a scrap of torn fabric, a single puff stuck to his
nose. The caption delivers the denial: "IT WAS LIKE THAT WHEN I SAT
DOWN."

## Run

With Python 3 and Pillow:

```sh
python3 main.py
```

This writes `/output/entry.png` (1024x1024 PNG), creating `/output`
if needed. The drawing is fully code-rendered and deterministic:
seeded fluff placement, supersampled shapes downscaled for clean
edges, no external assets.

## How it was built

Winner study of the closest finished denial family (a cat denying
everything, 6,257 entries) showed the winning pattern: one big
animal centred in the frame, the evidence stuck to its body, a
saintly/smug expression, few props, and the title or caption as the
denial punchline. This entry follows that pattern and was iterated
against an independent judge pass, which flagged that the wrecked
cushion itself was not readable; the torn halves were then enlarged
and moved in front of the seat so the source of the fluff is
unmistakable, and background fluff was thinned so the evidence on
the dog (crown, ears, paws, nose) carries the joke.
