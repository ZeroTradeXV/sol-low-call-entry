"""Entry program for the make.fun bounty "Prediction: Solana's Lowest Price in the Next 24 Hours".

Writes the entry text — one short line carrying a specific predicted
lowest SOL price in USD plus a few words on why — to entry.txt in the
output directory (/output by default; MAKEFUN_OUTPUT_DIR overrides it
outside the grader). Python 3, standard library only, deterministic.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "SOL's lowest print in the next 24 hours: $57.85 — a wick through yesterday's $58.63 low "
    "as the stops clustered under $58 fire, before buyers reclaim the round number."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY_TEXT)} characters")
    if "--verify" in os.sys.argv:
        written = target.read_text(encoding="utf-8")
        if written != ENTRY_TEXT + "\n":
            raise SystemExit("verify failed: written entry.txt differs from the embedded entry text")


if __name__ == "__main__":
    main()
