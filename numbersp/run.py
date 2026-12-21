#!/usr/bin/env python3
"""Vstupní bod NUMBERSP; zdroje povoluje výhradně enabled v sources.toml."""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, BASE)
sys.path.insert(0, os.path.join(BASE, "lib"))

from cli import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nUkončeno uživatelem.", flush=True)
