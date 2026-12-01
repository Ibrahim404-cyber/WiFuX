#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WiFuX — community vulnerable-router MODEL list sync.

This shares ONLY public router model names (like "Archer C20", "TL-WR841N").
It NEVER reads, stores or uploads BSSID, SSID, WPA PSK or location.

Usage:
    python vuln_update.py            # download the community list and merge it into vulnwsc.txt
    python vuln_update.py export     # write your local-only models to contribute_vulnwsc.txt

================================================================================
                    ★ Stay With IK — use only on authorized networks ★
================================================================================
"""

import os
import sys
import shutil
import urllib.request

# ── config ────────────────────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
COMMUNITY_URL = "https://raw.githubusercontent.com/Ibrahim404-cyber/WiFuX/main/vulnwsc.txt"
LOCAL_LIST = os.path.join(SCRIPT_DIR, "vulnwsc.txt")
CONTRIBUTE_FILE = os.path.join(SCRIPT_DIR, "contribute_vulnwsc.txt")

GREEN = "\033[1;32m"; RED = "\033[1;31m"; YELLOW = "\033[1;33m"
CYAN = "\033[1;36m"; RESET = "\033[0m"; BOLD = "\033[1m"

# ── helpers ───────────────────────────────────────────────────────────────────

def info(m): print(f" {CYAN}[*]{RESET} {m}")
def ok(m): print(f" {GREEN}[+]{RESET} {m}")
def warn(m): print(f" {YELLOW}[!]{RESET} {m}")
def err(m): print(f" {RED}[-]{RESET} {m}")


def model_only(line):
    """Return the safe, shareable part of a list line: everything before '#'
    (so any auto-added ESSID comment is dropped). Returns '' if empty."""
    return line.split("#", 1)[0].strip()


def read_lines(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read().splitlines()


def normalize(lines):
    """Keep unique, non-empty, comment-stripped model strings, preserving order."""
    seen = set()
    out = []
    for ln in lines:
        m = model_only(ln)
        if not m:
            continue
        if m not in seen:
            seen.add(m)
            out.append(m)
    return out


def fetch_community():
    info(f"Fetching community list from:\n     {COMMUNITY_URL}")
    req = urllib.request.Request(COMMUNITY_URL, headers={"User-Agent": "WiFuX-vuln-sync"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", errors="replace").splitlines()

# ── commands ──────────────────────────────────────────────────────────────────

def cmd_update():
    print(f"\n {BOLD}{CYAN}WiFuX{RESET} — vulnerable-router list update\n")
    try:
        community = normalize(fetch_community())
    except Exception as e:
        err(f"Could not fetch community list: {e}")
        warn("Check your internet connection and try again.")
        return 1

    local = normalize(read_lines(LOCAL_LIST))
    have = set(local)
    added = [m for m in community if m not in have]

    if not added:
        ok(f"Already up to date — {len(local)} models on record.")
        return 0

    if os.path.exists(LOCAL_LIST):
        shutil.copy2(LOCAL_LIST, LOCAL_LIST + ".bak")

    merged = local + added
    with open(LOCAL_LIST, "w", encoding="utf-8") as f:
        f.write("\n".join(merged) + "\n")

    ok(f"Merged {len(added)} new vulnerable router model(s).")
    info(f"Total models now: {len(merged)}  (backup: vulnwsc.txt.bak)")
    print()
    return 0


def cmd_export():
    print(f"\n {BOLD}{CYAN}WiFuX{RESET} — export contributions (models only)\n")
    local_models = normalize(read_lines(LOCAL_LIST))
    try:
        community = set(normalize(fetch_community()))
    except Exception:
        community = set()

    mine = [m for m in local_models if m not in community]
    if not mine:
        info("No local-only models to contribute — nothing to export.")
        info("(Everything in your list is already in the community list.)")
        return 0

    with open(CONTRIBUTE_FILE, "w", encoding="utf-8") as f:
        f.write("# WiFuX community list — contribution\n")
        f.write("# Public router model names only. NO BSSID / SSID / password / location.\n")
        f.write("# Submit by opening a Pull Request to vulnwsc.txt in the WiFuX repo.\n\n")
        f.write("\n".join(mine) + "\n")

    ok(f"Wrote {len(mine)} model(s) to: {CONTRIBUTE_FILE}")
    warn("Review the file, then submit it as a Pull Request to vulnwsc.txt.")
    print()
    return 0


def main():
    cmd = (sys.argv[1] if len(sys.argv) > 1 else "update").lower()
    if cmd in ("update", "sync", "pull"):
        return cmd_update()
    if cmd in ("export", "contribute"):
        return cmd_export()
    print("Usage: python vuln_update.py [update|export]")
    return 2


if __name__ == "__main__":
    sys.exit(main())
