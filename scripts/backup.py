"""
backup.py  -  Creates a zip backup of the Minecraft world folders.

Usage:
  Manual backup:
    python scripts/backup.py

  Auto-backup (runs every N minutes until Ctrl+C):
    python scripts/backup.py --auto
    python scripts/backup.py --auto --interval 60
"""

import os
import sys
import zipfile
import datetime
import time
import argparse

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
BASE_DIR    = os.path.join(SCRIPT_DIR, "..")
SERVER_DIR  = os.path.join(BASE_DIR, "server")
BACKUP_DIR  = os.path.join(BASE_DIR, "backups")

# PaperMC creates these world directories
WORLD_FOLDERS = ["world", "world_nether", "world_the_end"]

# Keep at most this many zip files; oldest are deleted automatically
MAX_BACKUPS = 10

# Default auto-backup interval in minutes
DEFAULT_INTERVAL = 30


# --------------------------------------------------------------------------- #
#  Core backup logic
# --------------------------------------------------------------------------- #

def _find_world_folders():
    """Returns [(name, absolute_path), …] for every world folder that exists."""
    found = []
    server_abs = os.path.abspath(SERVER_DIR)
    for name in WORLD_FOLDERS:
        path = os.path.join(server_abs, name)
        if os.path.isdir(path):
            found.append((name, path))
    return found


def create_backup():
    """
    Zips all existing world folders and saves them to backups/.
    Returns the path to the new archive, or None if no worlds were found.
    """
    backup_abs  = os.path.abspath(BACKUP_DIR)
    server_abs  = os.path.abspath(SERVER_DIR)
    os.makedirs(backup_abs, exist_ok=True)

    worlds = _find_world_folders()
    if not worlds:
        print("No world folders found in server/.")
        print("Has the server run at least once?")
        return None

    timestamp   = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"world-{timestamp}.zip"
    backup_path = os.path.join(backup_abs, backup_name)

    print(f"Creating backup: {backup_name}")

    total_files = 0
    skipped     = 0

    with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for folder_name, folder_path in worlds:
            print(f"  Adding {folder_name}/ …")
            for root, dirs, files in os.walk(folder_path):
                # Avoid platform junk directories
                dirs[:] = [d for d in dirs if d not in ("lost+found",)]
                for filename in files:
                    # session.lock is held by a running server; skip it
                    if filename == "session.lock":
                        continue
                    file_path = os.path.join(root, filename)
                    # Store with path relative to server/ so restoring is easy
                    arcname = os.path.relpath(file_path, server_abs)
                    try:
                        zf.write(file_path, arcname)
                        total_files += 1
                    except (PermissionError, OSError) as exc:
                        print(f"    WARNING: skipped {filename}: {exc}")
                        skipped += 1

    size_mb = os.path.getsize(backup_path) / (1024 * 1024)
    print(f"  {total_files} files compressed → {size_mb:.1f} MB"
          + (f"  ({skipped} skipped)" if skipped else ""))
    print(f"  Saved: {backup_path}")

    _rotate_backups(backup_abs)
    return backup_path


def _rotate_backups(backup_dir):
    """Deletes the oldest backups when there are more than MAX_BACKUPS."""
    try:
        zips = sorted(f for f in os.listdir(backup_dir) if f.endswith(".zip"))
        while len(zips) > MAX_BACKUPS:
            oldest = zips.pop(0)
            os.remove(os.path.join(backup_dir, oldest))
            print(f"  Removed old backup: {oldest}")
    except OSError:
        pass


# --------------------------------------------------------------------------- #
#  Auto-backup loop
# --------------------------------------------------------------------------- #

def auto_backup(interval_minutes):
    """Backs up on a recurring interval. Press Ctrl+C to stop."""
    print(f"Auto-backup active — every {interval_minutes} minute(s).")
    print("Press Ctrl+C to stop.\n")

    while True:
        create_backup()
        print(f"\nNext backup in {interval_minutes} minute(s) …\n")
        try:
            time.sleep(interval_minutes * 60)
        except KeyboardInterrupt:
            print("\nAuto-backup stopped.")
            break


# --------------------------------------------------------------------------- #
#  Restore helper (informational)
# --------------------------------------------------------------------------- #

def list_backups():
    """Prints available backups with their sizes."""
    backup_abs = os.path.abspath(BACKUP_DIR)
    zips = sorted(f for f in os.listdir(backup_abs) if f.endswith(".zip")) \
           if os.path.isdir(backup_abs) else []

    if not zips:
        print("No backups found in backups/")
        return

    print(f"Available backups ({len(zips)}):")
    for name in zips:
        size_mb = os.path.getsize(os.path.join(backup_abs, name)) / (1024 * 1024)
        print(f"  {name}  ({size_mb:.1f} MB)")

    print()
    print("To restore a backup:")
    print("  1. Stop the server.")
    print("  2. Delete (or rename) the world folders in server/.")
    print("  3. Extract the zip into the server/ directory.")


# --------------------------------------------------------------------------- #
#  Entry point
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Backup and restore Minecraft world folders."
    )
    parser.add_argument(
        "--auto", action="store_true",
        help="Run backups on a recurring interval (default: 30 min)."
    )
    parser.add_argument(
        "--interval", type=int, default=DEFAULT_INTERVAL,
        metavar="MINUTES",
        help=f"Minutes between auto-backups (default: {DEFAULT_INTERVAL})."
    )
    parser.add_argument(
        "--list", action="store_true",
        help="List available backups."
    )
    args = parser.parse_args()

    if args.list:
        list_backups()
    elif args.auto:
        auto_backup(args.interval)
    else:
        result = create_backup()
        sys.exit(0 if result else 1)
