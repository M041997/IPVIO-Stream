#!/usr/bin/env python3
"""Check repository Actions secret names only. No secret values are requested."""
import argparse
import re
import subprocess
import sys

REQUIRED = (
    "ANDROID_KEYSTORE_BASE64", "ANDROID_KEYSTORE_PASSWORD",
    "ANDROID_KEY_ALIAS", "ANDROID_KEY_PASSWORD", "TRAKT_CLIENT_ID",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="GitHub owner/repository to check")
    repo = parser.parse_args().repository
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+", repo):
        parser.error("Expected owner/repository")
    try:
        result = subprocess.run(
            ["gh", "secret", "list", "--repo", repo, "--app", "actions",
             "--json", "name", "--jq", ".[].name"],
            check=True, capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        print("Could not list repository secrets. Check gh auth status and repository permissions.",
              file=sys.stderr)
        return 2

    configured = set(result.stdout.upper().splitlines())
    missing = [name for name in REQUIRED if name not in configured]
    if missing:
        print("Missing repository secrets for " + repo + ": " + ", ".join(missing))
        print("Check inherited organization secrets separately. See docs/RELEASE.md before publishing.")
        return 1
    print("Required names found for " + repo + ". Values and signing certificate remain unverified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
