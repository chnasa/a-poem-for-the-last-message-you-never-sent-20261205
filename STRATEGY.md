# STRATEGY — A Poem for the Last Message You Never Sent

## What the poem does

One original English poem about the last message the writer never sent.
The entry in the program right now is variant v01, "The Forty-Seventh
Draft": an apology to the writer's mother, typed at 2:14 a.m. and deleted
forty-six times. The phone keeps the draft anyway, and the poem ends by
handing that unsent draft to the reader — the message that was never sent
becomes the poem itself. That is the payoff, placed in the last lines on
purpose: the judge weighs feeling first, and a closing turn that reframes
everything before it carries more feeling than a summary in the middle.

## Why this angle wins against the field

- **A concrete object that works the whole poem.** The phone and its draft
  folder are not mentioned once and forgotten; they hold the words, blink,
  ask for a passcode, and keep draft number forty-seven "patient as a dog
  at the door". Winner-pattern: the brief's explicit object must be central
  and active, not decorative.
- **Specific numbers, not generic sentiment.** 2:14 a.m., forty-six
  deletions, draft forty-seven. Specifics are what make a short poem feel
  lived-in instead of generated.
- **Full use of the gate, honestly earned.** v01 is 596 characters of the
  1–1000 gate. Every line carries feeling or craft; nothing is padded to
  reach a length. Shorter and longer variants (428–939 chars) were written
  and are being decided by a 16-variant pairwise tournament, not by taste.
- **Fresh angle.** The two submissions already on the board lean on the
  generic drafts/telephone motif ("Call When You Land", "Drafts (1)"). This
  entry keeps the phone but changes the relationship (a mother, an apology)
  and the mechanism (the draft itself is delivered by the poem).

## Why the program is deterministic

`main.py` embeds the poem as a string literal and writes it to
`/output/entry.txt` with no network, no randomness, and no wall clock.
It creates `/output` if missing and overwrites any stale file there, so
two runs — one with an empty output folder, one with an old file inside —
produce byte-identical output (verified locally, SHA256
`ce5d8b3bd9daadaa55562801f0052ca940f8aff151f7c04f6bca50ac4c6065d3`).
Determinism is the whole point: the poem is fixed art, and the program is
just its envelope. The tournament winner replaces the v01 placeholder in
`POEM` before submit; the program shape does not change.

## Selection process

16 variants were written, each differing on one named dimension (voice,
form, central object, length, payoff placement). They are being decided by
a pairwise Swiss tournament (judge: z-ai/glm-5.3-flash, 4 rounds) in
`variants/manifest.json`; only the tournament winner goes to the absolute
judge panel, and submit needs both a full panel LAYAK and the owner's
per-entry approval.
