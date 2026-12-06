#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December 2026 — make.fun entry.

One exact price call plus one sentence of concrete reasoning, written to
/output/entry.txt (1-240 UTF-8 characters, as the bounty rules require).

Deterministic, stdlib only.
"""

import os

CALL_USD = 44850

ENTRY_TEXT = (
    "Bitcoin daily close, 7 December 2026 (Binance BTC/USDT): $44,850. "
    "The $41,034 wick flushed leveraged longs, Coinbase spot bids are the "
    "strongest since February, and spot holding above $43,500 carries the "
    "close to $44,850."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text.encode("utf-8")) <= 240, "entry.txt must be 1-240 chars"
    assert text.strip(), "entry.txt must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
