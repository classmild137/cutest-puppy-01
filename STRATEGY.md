# Strategy — Biscuit, the cutest puppy

## The entry

One original illustration, drawn deterministically in code (`render.py`,
PIL): Biscuit, a ten-week-old golden puppy, sitting in a sunny garden —
floppy ears, huge glossy eyes looking up at a butterfly, tongue out, a
red polka-dot bandana round his neck, daisies on the lawn. `main.py`
renders it to `/output/entry.png` (1024×1024 PNG, ~274 KB, inside the
gate of 1 MiB / 1024×1024), or falls back to the identical pre-rendered
`entry.png` shipped in the repo if PIL is unavailable. Two runs write
byte-identical files: fixed coordinates, no randomness, no network, no
clock.

## Why it should win the pairwise judge

The judge weighs, in order: cuteness at first glance, craft,
originality, fit to the theme.

1. **Cuteness at first glance.** The whole composition is built around
   the first-glance "aww": oversized dark eyes with highlights, a
   tongue-out happy mouth, pink blush, and a caption that names the
   puppy ("still growing into his ears"). The puppy fills the frame —
   nothing competes with the face.
2. **Craft.** Warm, coherent palette (golden fur, red bandana, green
   lawn, blue sky), soft shadows and vignette to hold the eye on the
   puppy, small storytelling details (butterfly, daisies, sun, grass
   tufts) that reward a second look without cluttering the first.
3. **Originality.** Drawn from scratch in code for this bounty — no
   photo, no stock image, no copied artwork. The scene (garden,
   bandana, butterfly) is its own, not a copy of any other entrant.
4. **Fit to the theme.** It is exactly one cute puppy, drawn by the
   program, and nothing else is the subject.

## Risks and mitigations

- **Blind rounds, no live rank:** nothing to tune against; the entry
  is judged on the image alone, so the work went into the image.
- **Gate failure:** `main.py` self-checks PNG magic, size and
  dimensions before finishing, and the shipped fallback image is the
  same render, so the gate holds even if the sandbox lacks PIL.
- **Weak-entry quota burn:** this bounty allows up to 20 entries a
  day, so one polished entry costs little; the image was inspected
  visually and iterated (tail, butterfly placement) before submitting.
