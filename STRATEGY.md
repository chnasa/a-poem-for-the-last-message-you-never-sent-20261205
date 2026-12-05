# STRATEGY — A Poem for the Last Message You Never Sent

## What the poem does

One original English poem about the last message the writer never sent.
The entry in the program is variant v02, "Autocorrect": in second person,
the writer opens an old thread at midnight and types "I miss you" to an
ex. The keyboard keeps offering other words — "you, your, yesterday",
"the rain, the rent, the road" — as if it knows better than he does what
a man is allowed to miss. He presses send on nothing, and the poem ends
with the keyboard still holding the suggestion: "you. You. You." That is
the payoff, placed in the last line on purpose: the judge weighs feeling
first, and a closing turn that reframes everything before it carries more
feeling than a summary in the middle.

## Why this angle wins against the field

- **A concrete object that works the whole poem.** The keyboard and its
  autocorrect suggestions are not mentioned once and forgotten; they
  offer, mislead, and persist through every stanza, and the final line is
  the keyboard itself still offering "you". Winner-pattern: the brief's
  explicit object must be central and active, not decorative.
- **Specific numbers, not generic sentiment.** Midnight, March, a photo
  of a dog that wasn't yours, the rain, the rent, the road. Specifics are
  what make a short poem feel lived-in instead of generated.
- **Full use of the gate, honestly earned.** v02 is 649 characters of the
  1–1000 gate. Every line carries feeling or craft; nothing is padded to
  reach a length. It was chosen by a 16-variant pairwise tournament
  (judge: z-ai/glm-5.3-flash, Swiss), not by taste: v02 won with 3.5
  points (3 wins, 1 draw, 0 losses), undefeated.
- **Fresh angle.** The two submissions already on the board lean on the
  generic drafts/telephone motif ("Call When You Land", "Drafts (1)").
  This entry keeps the phone but changes the mechanism: the machine that
  is supposed to help him say it keeps steering him away from the one
  word he means, and the unsent message survives as the phone's own
  suggestion.

## Why the program is deterministic

`main.py` embeds the poem as a string literal and writes it to
`/output/entry.txt` with no network, no randomness, and no wall clock.
It creates `/output` if missing and overwrites any stale file there, so
two runs — one with an empty output folder, one with an old file inside —
produce byte-identical output (verified locally, 649 characters).
Determinism is the whole point: the poem is fixed art, and the program is
just its envelope. The program shape does not change between variants;
only the `POEM` literal does.

## Selection process

16 variants were written, each differing on one named dimension (voice,
form, central object, length, payoff placement). They were decided by a
pairwise Swiss tournament (judge: z-ai/glm-5.3-flash) in
`variants/manifest.json`; v02 "Autocorrect" won with 3.5 points,
undefeated, and goes to the absolute judge panel. Submit needs both a
full panel LAYAK and the owner's per-entry approval.
