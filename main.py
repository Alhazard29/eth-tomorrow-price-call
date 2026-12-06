"""Writes one short ETH forecast for the next day to entry.txt.

Standard library only, no network, no arguments. The output folder comes
from MAKEFUN_OUTPUT_DIR (default /output). The folder is created if it is
missing and nothing else about it is changed.
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 600

# Call, thesis (one mechanism: the validator exit queue) and invalidation.
FORECAST = (
    "ETH drifts down to $1,305 by Monday's close, from $1,350. The crowd "
    "says sellers are exhausted; the validator exit queue says otherwise: "
    "21,883 ETH on 28 Nov, 631,712 ETH now (CryptoKeyhole). The protocol "
    "releases at most 57,600 ETH a day, so about $78M of unstaked supply "
    "unlocks daily for 11 days, more than Friday's whole $70M ETF outflow, "
    "with no weekends off. Liquidations burn out; this seller runs on a "
    "schedule, so bounces get fed: a 3% grind, not a crash. Wrong on a "
    "4-hour Binance close above $1,374, where ETH traded a day ago: that "
    "would mean the supply is absorbed."
)


def check_text(text):
    """Refuse a text the gate would reject: empty, blank or too long."""
    if not text.strip():
        raise ValueError("forecast is empty or only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("forecast is %d characters, allowed %d to %d"
                         % (len(text), MIN_CHARS, MAX_CHARS))
    if text != text.strip():
        raise ValueError("forecast has leading or trailing white space")


def main():
    check_text(FORECAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = FORECAST.encode("utf-8")
    # Bytes in, bytes out: no newline translation and no trailing newline.
    with open(path, "wb") as handle:
        handle.write(payload)
    # Read back so a short or altered write fails loudly, not silently.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("entry.txt does not match the forecast")
    check_text(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
