# Bash & PowerShell IOC Scanner CLI

[![Free Online Deobfuscator](https://img.shields.io/badge/free%20online-Bash%20%26%20PowerShell-10b981)](https://decodesrc.com/tools/bash-deobfuscator?utm_source=github&utm_medium=badge&utm_campaign=bash-cli)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Lightweight read-only Blue-Team CLI to scan Linux servers, cron jobs, and CI repositories for obfuscated `.sh` scripts, `curl | bash` droppers, self-extracting `tail -n +N "$0"` payloads, and PowerShell `-EncodedCommand` one-liners.

## Usage
```bash
python3 bash_ioc_scan.py /etc/cron.d /tmp ./scripts
```

## Full Static Unpacking (100% Free Online)
To statically unpack multi-layer `base64` / `gzip` / `eval` / `xxd` / `makeself` / `shc` / PowerShell `-EncodedCommand` scripts without executing them:
→ **[DecodeSRC Free Bash & PowerShell Deobfuscator](https://decodesrc.com/tools/bash-deobfuscator?utm_source=github&utm_medium=readme&utm_campaign=bash-cli)**
