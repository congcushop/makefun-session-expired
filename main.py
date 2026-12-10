#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts"""
import os

TEXT = "Your session has expired: log in again to prove you are you, even though the site just forgot you — your form is gone, but your password still works."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
