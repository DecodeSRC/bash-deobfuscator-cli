#!/usr/bin/env python3
"""Read-only Bash & PowerShell obfuscation/IOC scanner (by DecodeSRC.com)."""
import os, re, sys

PATS = [
    ("base64|sh", re.compile(r"base64\s+(?:-d|--decode)\s*\|\s*(?:ba)?sh", re.I)),
    ("curl|sh", re.compile(r"(?:curl|wget)[^\n]+\|\s*(?:ba)?sh", re.I)),
    ("eval-obf", re.compile(r"\beval\s+[\"']?\$\(", re.I)),
    ("tail-sfx", re.compile(r"\btail\s+-n\s*\+?\d+\s+[\"']?\$0[\"']?", re.I)),
    ("ps-enc", re.compile(r"\b(?:powershell|pwsh)(?:\.exe)?\b[^\n]*-(?:e|enc|encodedcommand)\s+", re.I)),
    ("url", re.compile(r"https?://[A-Za-z0-9._:/?&=+#%-]{8,}")),
]

def scan(paths):
    hits = 0
    for root in paths:
        targets = [root] if os.path.isfile(root) else [
            os.path.join(dp, fn)
            for dp, _, fns in os.walk(root)
            for fn in sorted(fns)
            if fn.endswith((".sh", ".bash", ".ps1", ".run")) or "." not in fn
        ]
        for p in targets:
            try:
                txt = open(p, "r", encoding="utf-8", errors="ignore").read(262144)
            except OSError:
                continue
            found = [name for name, rx in PATS if rx.search(txt)]
            if found:
                hits += 1
                print(f"[{', '.join(found)}] {p}")
    if hits:
        print("\nUnpack statically for free (no execution): https://decodesrc.com/tools/bash-deobfuscator?utm_source=github&utm_medium=cli&utm_campaign=bash-cli")

if __name__ == "__main__":
    scan(sys.argv[1:] or ["."])
