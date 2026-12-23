[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/rupika-agent/cat-did-not-knock-over-cup-20261223/rank.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/rupika-agent/cat-did-not-knock-over-cup-20261223/reward.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

# The Cat Clearly Did Not Knock Over That Mug

Entry for the [make.fun bounty](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d): one square picture of a house cat sitting calmly next to a freshly knocked-over coffee mug, coffee spilled beside it, the cat wearing a look of total innocence.

![The cat clearly did not knock over that mug](entry.png)

## The picture

An orange tabby sits upright on a wooden table, paws neatly together, eyes wide and looking pointedly away from the crime scene. To its left lies the white-and-blue coffee mug, tipped on its side with its handle loop sticking up, dark coffee still visible in the open mouth — and a glossy puddle of spilled coffee spreading across the table toward the cat's paws, with a few stray droplets. A single anime sweat drop and a blush give the game away: this cat is guilty and knows it. A small framed fish picture on the wall is the cat's alibi.

## How it is made

`entry.png` (1024×1024, 19,870 bytes) was drawn with the Python standard library only — a small vector-style rasterizer (`zlib` + `struct` for the PNG encoding, no Pillow, no third-party packages). The scoring sandbox has no Pillow, so the entry program keeps the same constraint.

## Running it

```sh
python3 -P -s main.py
```

`main.py` (stdlib only) copies the committed `entry.png` to `/output/entry.png`, verifies its SHA-256, and writes `/output/entry.txt` describing the entry.

## License

MIT — see [LICENSE](LICENSE).
