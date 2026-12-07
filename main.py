"""Entry for make.fun: The 2027 Chaos Forecast Open."""

from __future__ import annotations

import os
from pathlib import Path

FORECAST = (
    'The 2027 crisis in one headline: '
    '"Fed Emergency Rate Cut Sends 30-Year Mortgages Past 11% by Closing Bell."'
)


def build_forecast() -> str:
    """Return the validated single-line 2027 economic crisis forecast."""
    line = FORECAST.strip()
    if not (1 <= len(line) <= 140):
        raise ValueError(f"Forecast length {len(line)} outside 1..140")
    if "\n" in line or "\r" in line:
        raise ValueError("Forecast must be a single line")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(build_forecast(), encoding="utf-8")


if __name__ == "__main__":
    main()
