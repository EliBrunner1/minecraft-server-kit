#!/usr/bin/env bash
# ============================================================
#  start.sh  -  Minecraft Server launcher (macOS / Linux)
#
#  FIRST TIME?  Run setup from the project root:
#    python3 scripts/setup.py
#
#  Setup will regenerate this file with your RAM settings.
# ============================================================

cd "$(dirname "$0")" || exit 1

if [ ! -f "paper.jar" ]; then
    echo
    echo " ERROR: paper.jar is missing."
    echo " Run:   python3 scripts/setup.py   from the project root."
    echo
    exit 1
fi

echo
echo " Run setup first:  python3 scripts/setup.py"
echo
