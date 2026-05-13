#!/usr/bin/env python3
"""Restore the Mochi Roundeye Cat Codex pet zip from a base64 text file.

By default this script writes `pets/mochi-roundeye-cat.zip` next to the
base64 source file. Pass `--extract` to also install/extract the pet to
`~/.codex/pets/mochi-roundeye-cat/`.
"""

from __future__ import annotations

import argparse
import base64
import shutil
import sys
import zipfile
from pathlib import Path

PET_ID = "mochi-roundeye-cat"
ZIP_NAME = f"{PET_ID}.zip"
B64_NAME = f"{ZIP_NAME}.b64"


def default_pets_dir() -> Path:
    """Return the cross-platform Codex pets directory under the user home."""
    return Path.home() / ".codex" / "pets"


def restore_zip(base_dir: Path) -> Path:
    """Decode the base64 file in base_dir and write the restored zip."""
    b64_path = base_dir / B64_NAME
    zip_path = base_dir / ZIP_NAME

    if not b64_path.is_file():
        raise FileNotFoundError(f"Base64 source not found: {b64_path}")

    encoded = b64_path.read_bytes()
    try:
        zip_bytes = base64.b64decode(b"".join(encoded.split()), validate=True)
    except ValueError as exc:
        raise ValueError(f"Invalid base64 content in {b64_path}") from exc

    zip_path.write_bytes(zip_bytes)
    return zip_path


def extract_pet(zip_path: Path, pets_dir: Path) -> Path:
    """Extract the restored pet zip into the Codex pets directory."""
    pets_dir.mkdir(parents=True, exist_ok=True)
    target_dir = pets_dir / PET_ID

    if target_dir.exists():
        shutil.rmtree(target_dir)

    with zipfile.ZipFile(zip_path) as archive:
        archive.extractall(pets_dir)

    if not target_dir.is_dir():
        raise RuntimeError(f"Expected extracted pet directory was not created: {target_dir}")

    return target_dir


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Restore pets/mochi-roundeye-cat.zip from pets/mochi-roundeye-cat.zip.b64."
    )
    parser.add_argument(
        "--extract",
        action="store_true",
        help="also extract/install the pet to ~/.codex/pets/mochi-roundeye-cat/",
    )
    parser.add_argument(
        "--pets-dir",
        type=Path,
        default=default_pets_dir(),
        help="installation directory used with --extract (default: ~/.codex/pets)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    base_dir = Path(__file__).resolve().parent

    try:
        zip_path = restore_zip(base_dir)
        print(f"Restored zip: {zip_path}")

        if args.extract:
            target_dir = extract_pet(zip_path, args.pets_dir.expanduser())
            print(f"Extracted pet: {target_dir}")
        else:
            print("Extraction skipped. Run again with --extract to install the pet.")

        return 0
    except Exception as exc:  # pragma: no cover - command-line error reporting
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
