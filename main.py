#!/usr/bin/env python3
"""Entrypoint (program/v1): write the One-Liner Groan-Off entry.

The joke itself, the candidate pool it was picked from, and the
selection scoring live in entry_source.py; this thin wrapper only
runs it, so the graded program and the documented source stay in sync.
"""

from entry_source import main

if __name__ == "__main__":
    main()
