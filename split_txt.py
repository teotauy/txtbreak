#!/usr/bin/env python3
import argparse
import math
import os
from pathlib import Path


def split_text_to_files(input_path: Path, out_dir: Path, chunk_size: int) -> list[Path]:
    text = input_path.read_text(encoding="utf-8")
    total_parts = max(1, math.ceil(len(text) / chunk_size)) if text else 0
    width = max(3, len(str(total_parts))) if total_parts else 3

    out_dir.mkdir(parents=True, exist_ok=True)

    output_paths: list[Path] = []
    for idx in range(total_parts):
        start = idx * chunk_size
        end = start + chunk_size
        chunk = text[start:end]
        file_name = f"{input_path.stem}_{idx + 1:0{width}d}.txt"
        output_path = out_dir / file_name
        output_path.write_text(chunk, encoding="utf-8")
        output_paths.append(output_path)

    return output_paths


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Split a TXT file into sequential 10,000-character chunks."
    )
    parser.add_argument("input_file", type=Path, help="Path to the input TXT file")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Directory to write output files (defaults to input file directory)",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=10_000,
        help="Number of characters per output file (default: 10000)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path: Path = args.input_file
    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")
    if input_path.suffix.lower() != ".txt":
        raise SystemExit("Input file must be a .txt file")
    if args.chunk_size <= 0:
        raise SystemExit("Chunk size must be a positive integer")

    out_dir = args.out_dir or input_path.parent
    output_paths = split_text_to_files(input_path, out_dir, args.chunk_size)

    if not output_paths:
        print("Input file was empty; no output files created.")
        return

    print(f"Created {len(output_paths)} files in {out_dir}")


if __name__ == "__main__":
    main()
