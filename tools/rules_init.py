#!/usr/bin/env python3
"""Thin entrypoint for the reusable rulekit CLI."""

from __future__ import annotations

from rulekit.cli import main


if __name__ == "__main__":
    raise SystemExit(main())
