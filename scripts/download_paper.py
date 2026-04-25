"""
download_paper.py  -  Downloads the latest stable PaperMC server jar.

Run standalone:  python scripts/download_paper.py
The jar is saved as  server/paper.jar.
"""

import urllib.request
import urllib.error
import json
import os
import sys
import hashlib

PAPER_API = "https://api.papermc.io/v2/projects/paper"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SERVER_DIR = os.path.join(SCRIPT_DIR, "..", "server")


# --------------------------------------------------------------------------- #
#  API helpers
# --------------------------------------------------------------------------- #

def _fetch_json(url):
    """GETs a URL and parses the JSON response. Exits on network error."""
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.URLError as exc:
        print(f"ERROR: Could not reach PaperMC API: {exc}")
        print("       Check your internet connection and try again.")
        sys.exit(1)
    except json.JSONDecodeError:
        print("ERROR: Unexpected response from PaperMC API (not valid JSON).")
        sys.exit(1)


def _get_latest_version():
    """Returns the newest stable Minecraft version string supported by PaperMC."""
    data = _fetch_json(PAPER_API)
    versions = data.get("versions", [])
    if not versions:
        print("ERROR: PaperMC API returned no versions.")
        sys.exit(1)

    # Versions are listed oldest → newest.
    # Filter out snapshots / pre-releases (contain letters after the numbers).
    def is_stable(v):
        return all(c.isdigit() or c == "." for c in v)

    stable = [v for v in versions if is_stable(v)]
    return stable[-1] if stable else versions[-1]


def _get_latest_build(version):
    """Returns the build dict for the newest 'default' (stable) build of version."""
    data = _fetch_json(f"{PAPER_API}/versions/{version}/builds")
    builds = data.get("builds", [])
    if not builds:
        print(f"ERROR: No builds found for PaperMC {version}.")
        sys.exit(1)

    stable = [b for b in builds if b.get("channel") == "default"]
    return (stable[-1] if stable else builds[-1])


# --------------------------------------------------------------------------- #
#  Download
# --------------------------------------------------------------------------- #

def download_paper(dest_dir=None):
    """
    Downloads the latest stable PaperMC jar into dest_dir (default: server/).
    Verifies the SHA-256 hash supplied by the API.
    Returns the path to the saved jar.
    """
    if dest_dir is None:
        dest_dir = os.path.abspath(DEFAULT_SERVER_DIR)

    os.makedirs(dest_dir, exist_ok=True)

    print("  Fetching latest PaperMC version info …")
    version = _get_latest_version()
    print(f"  Minecraft version : {version}")

    build_info  = _get_latest_build(version)
    build_num   = build_info["build"]
    print(f"  PaperMC build     : #{build_num}")

    # Locate the application download entry
    app = build_info.get("downloads", {}).get("application", {})
    jar_name     = app.get("name", f"paper-{version}-{build_num}.jar")
    sha256_expected = app.get("sha256")

    download_url = (
        f"{PAPER_API}/versions/{version}"
        f"/builds/{build_num}/downloads/{jar_name}"
    )

    dest_path = os.path.join(dest_dir, "paper.jar")
    tmp_path  = dest_path + ".tmp"

    print(f"  Downloading {jar_name} …")

    def _progress(count, block_size, total_size):
        if total_size > 0:
            pct = min(100, count * block_size * 100 // total_size)
            bar = "█" * (pct // 5) + "░" * (20 - pct // 5)
            print(f"\r  [{bar}] {pct:3d}%", end="", flush=True)

    try:
        urllib.request.urlretrieve(download_url, tmp_path, reporthook=_progress)
        print()  # newline after progress bar
    except urllib.error.URLError as exc:
        print(f"\nERROR: Download failed: {exc}")
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        sys.exit(1)

    # Verify integrity
    if sha256_expected:
        print("  Verifying SHA-256 …", end=" ")
        sha256 = hashlib.sha256()
        with open(tmp_path, "rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                sha256.update(chunk)
        actual = sha256.hexdigest()
        if actual != sha256_expected:
            print("FAILED")
            print(f"  Expected : {sha256_expected}")
            print(f"  Got      : {actual}")
            print("  The downloaded file may be corrupted. Please try again.")
            os.remove(tmp_path)
            sys.exit(1)
        print("OK")

    # Atomic rename so we never leave a partial jar in place
    os.replace(tmp_path, dest_path)
    print(f"  Saved to : {dest_path}")
    return dest_path


if __name__ == "__main__":
    download_paper()
    print("\nPaperMC download complete.")
