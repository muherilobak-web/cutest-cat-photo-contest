# Cutest Cat Photo Contest — Entry

[![Cutest Cat Photo Contest](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/muherilobak-web/cutest-cat-photo-contest/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/muherilobak-web/cutest-cat-photo-contest/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

An original kitten illustration, drawn entirely by code.

## What the picture shows

A chubby orange tabby kitten sitting on a round rug, caught in one small
moment: head tilted, big amber eyes looking up, one front paw raised and
reaching toward a purple butterfly fluttering just out of reach, a little
tongue peeking out of its smile. Its striped tail curls up happily on the
right, a pink ball of yarn rests nearby with a single loose strand winding
toward its resting paw, and small pink hearts and white sparkles float
around — all on a warm peach-to-cream gradient with a soft glow.

## Structure

- `draw.py` — the program that draws the illustration with Pillow. Run it
  here, once, to produce `entry.png`. Deterministic, no network, no image
  files read.
- `main.py` — the entrypoint. It uses **only the Python standard library**:
  it copies the `entry.png` sitting next to it into
  `$MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset) as
  `entry.png`, with file mode 0644. No network, no dependencies, no
  randomness — so it also runs in a sandbox that has no Pillow installed.
- `entry.png` — the rendered illustration (1024×1024 PNG, well under the
  1 MB limit), committed alongside the code so `main.py` can copy it.
- `main-v1.py`, `entry-v1.png` — the previous version, kept for reference.

## How to run

```bash
# Regenerate the illustration (needs Pillow):
python3 draw.py

# Produce the entry output (standard library only):
python3 main.py
```

Requirements: Python 3.12; Pillow (`pip install Pillow`) only for
`draw.py`. `main.py` needs nothing beyond the standard library.

Running `main.py` twice produces a byte-identical file — verified with
matching SHA-256 hashes.

## License

MIT — see `LICENSE`.
