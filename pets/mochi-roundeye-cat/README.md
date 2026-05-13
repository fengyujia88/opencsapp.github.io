# Mochi Roundeye Cat

Custom Codex pet package generated from the uploaded kitten reference. The sprite keeps the reference cat's round face, upright triangular ears, cream-and-golden fur, white muzzle/chest, oversized glossy dark eyes, and small pink nose in a simple pixel style.

## Text-only package contents

This repository stores the pet in text-only form so it can be recovered from Codex UI diffs without exporting binary files:

- `pet.json` — Codex pet manifest.
- `../mochi-roundeye-cat.zip.b64` — base64 text encoding of the complete pet zip.
- `../restore-mochi-roundeye-cat-zip.py` — cross-platform restore helper.

After restoration, the zip contains `spritesheet.webp`, a transparent 8-column × 9-row animation sheet with 192×208 px frames.

## Animation rows

1. Idle
2. Walk
3. Jump
4. Wave / greeting
5. Sleep
6. Blink
7. Happy bounce
8. Sit / wait
9. Sparkle

## Restore and install

From the repository root, run:

```bash
python pets/restore-mochi-roundeye-cat-zip.py --extract
```

The script restores `pets/mochi-roundeye-cat.zip` from the base64 text file and, with `--extract`, installs it to `~/.codex/pets/mochi-roundeye-cat/`. Then choose **Mochi Roundeye Cat** in **Settings > Appearance > Pets**.
