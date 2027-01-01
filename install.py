#!/usr/bin/env python3
"""Register the seven skills locally. Dry run by default, never overwrite."""
import argparse
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
NAMES = ("software-architecture", "backend-development", "frontend-development",
         "software-quality-gate", "software-security-review", "web-release-gate",
         "ui-design-system")

def plan(home):
    home = Path(home).resolve(strict=True)
    base = home / ".agents" / "skills"
    for directory in (home / ".agents", base):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            raise ValueError(f"Unsafe install directory: {directory}")
    entries = []
    for name in NAMES:
        source = ROOT / "skills" / name
        if not (source / "SKILL.md").is_file():
            raise ValueError(f"Missing skill: {source}")
        legacy = home / ".codex" / "skills" / name
        if os.path.lexists(legacy):
            raise ValueError(f"Existing legacy skill: {legacy}")
        dest = base / name
        if os.path.lexists(dest) and not (dest.is_symlink() and dest.resolve() == source.resolve()):
            raise ValueError(f"Conflict: {dest}")
        entries.append((source, dest))
    return entries

def run(home, apply=False, uninstall=False):
    for source, dest in plan(home):
        exists = os.path.lexists(dest)
        action = ("remove" if exists else "keep") if uninstall else ("keep" if exists else "create")
        print(f"{action}: {dest}")
        if not apply or action == "keep":
            continue
        if action == "remove":
            dest.unlink()
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.symlink_to(source, target_is_directory=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    args = parser.parse_args()
    try:
        run(args.home, args.apply, args.uninstall)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
