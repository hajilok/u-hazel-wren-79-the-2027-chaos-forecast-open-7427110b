"""Entry for make.fun: The 2027 Chaos Forecast Open."""

from __future__ import annotations

import os
from pathlib import Path

FORECAST = (
    "In the 2027 economic crisis, gas stations will post "
    "$6.00 cash, $7.50 card: a 25% tax on trusting a bank until Friday."
)


def build_forecast() -> bytes:
    """Return the validated single-line UTF-8 forecast bytes (1..140 chars)."""
    line = FORECAST.strip()
    if not line or not (1 <= len(line) <= 140):
        raise ValueError(f"Forecast length {len(line)} outside 1..140")
    if "\n" in line or "\r" in line:
        raise ValueError("Forecast must be a single line")
    if not all(32 <= ord(ch) <= 126 for ch in line):
        raise ValueError("Forecast must contain only printable ASCII")
    data = line.encode("utf-8")
    if len(data) > 140:
        raise ValueError(f"Encoded byte length {len(data)} exceeds 140")
    return data


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(build_forecast())


if __name__ == "__main__":
    main()
