#!/usr/bin/env python3
"""Entry for make.fun bounty u-namduong-dev1809-the-text-your-phone-sends-at-1-6b11d8b8 by @piratedyan-02. Deterministic."""
import os
from pathlib import Path
TEXT = "I'm at 1%. Tell my charger I loved it, delete my browser history, and please stop shaking me like that helps."
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
