#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke — make.fun one-liner entry.

Lelucon satu baris tentang ponsel yang mati di 1%.
Writes exactly one line to /output/entry.txt (Python 3 stdlib only).

Pola pemenang yang dipakai: adegan yang langsung dikenali (teks
perpisahan di 1%) + orang bernama (Ana) + belokan tak terduga (pesan
terpotong "I love yo" melahirkan pacar baru bernama Yo) + berhenti tepat
setelah twist. Hangat dan self-recognising, bukan mengejek orang.
Panjang teks: 119 karakter (batas 140).
"""

import os

LINE = "My phone died at 1% while texting Ana 'I love you' — it sent 'I love yo', and she's been dating Yo for three weeks now."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    if not text.strip():
        raise SystemExit("line must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be exactly one line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
