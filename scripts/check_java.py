"""
check_java.py  -  Verifies that Java 21 or newer is installed.

Run standalone:  python scripts/check_java.py
"""

import subprocess
import sys
import re
import platform

REQUIRED_VERSION = 21


def get_java_version():
    """
    Runs 'java -version' and returns (major_version_int, raw_output_str).
    Returns (None, None) if Java is not found or cannot be run.
    """
    try:
        # java -version writes to stderr on all major JDKs
        result = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        output = result.stderr or result.stdout

        # Matches: 'openjdk version "21.0.2"' or 'java version "1.8.0_291"'
        match = re.search(r'version "(\d+)(?:\.(\d+))?', output)
        if match:
            major = int(match.group(1))
            # Old Java versioning: 1.8 = Java 8, 1.11 does not exist so this is safe
            if major == 1 and match.group(2):
                major = int(match.group(2))
            return major, output.strip()

    except FileNotFoundError:
        pass  # java not in PATH
    except subprocess.TimeoutExpired:
        pass  # java hung for some reason

    return None, None


def print_install_instructions():
    """Prints platform-appropriate Java 21 install instructions."""
    os_name = platform.system()

    print()
    print("=" * 60)
    print("  Java 21+ Required")
    print("=" * 60)

    if os_name == "Windows":
        print("""
Download and install Java 21 for Windows:

  Option 1 - Eclipse Temurin (Recommended):
    https://adoptium.net/temurin/releases/?version=21
    -> Download the Windows x64 .msi and run it.

  Option 2 - Microsoft Build of OpenJDK:
    https://learn.microsoft.com/java/openjdk/download#openjdk-21

After installing:
  1. Close this window completely.
  2. Open a NEW Command Prompt or PowerShell.
  3. Run:  java -version
     You should see version 21 or higher.
  4. Run setup again:  python scripts\\setup.py
""")

    elif os_name == "Darwin":
        print("""
Install Java 21 on macOS:

  Option 1 - Homebrew (if you have Homebrew installed):
    brew install --cask temurin@21

  Option 2 - Installer:
    https://adoptium.net/temurin/releases/?version=21
    -> Download the macOS .pkg and run it.

After installing, open a new Terminal and run:
  java -version
""")

    else:  # Linux
        print("""
Install Java 21 on Linux:

  Ubuntu / Debian:
    sudo apt update && sudo apt install openjdk-21-jdk

  Fedora / RHEL / CentOS:
    sudo dnf install java-21-openjdk

  Arch Linux:
    sudo pacman -S jdk21-openjdk

  Or download a binary from:
    https://adoptium.net/temurin/releases/?version=21

After installing, run:  java -version
""")

    print("=" * 60)
    print()


def check_java(silent=False):
    """
    Checks whether Java 21+ is installed and in PATH.

    Returns True if OK, False otherwise.
    When silent=False, prints status messages and install instructions on failure.
    """
    version, raw_output = get_java_version()

    if version is None:
        if not silent:
            print("ERROR: Java is not installed or not found in PATH.")
            print_install_instructions()
        return False

    if version < REQUIRED_VERSION:
        if not silent:
            detected_line = raw_output.splitlines()[0] if raw_output else "unknown"
            print(f"ERROR: Java {version} is installed, but Java {REQUIRED_VERSION}+ is required.")
            print(f"       Detected: {detected_line}")
            print_install_instructions()
        return False

    if not silent:
        print(f"  Java {version} detected. Version check passed.")

    return True


if __name__ == "__main__":
    ok = check_java()
    sys.exit(0 if ok else 1)
