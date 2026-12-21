#!/usr/bin/env python3
"""Safely install the bundled Claude Code configuration.

The package is intentionally offline and self-contained.  A normal invocation
only previews the changes.  Pass ``--apply`` to write them, or ``--check`` to
verify an existing installation.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import sys
from dataclasses import dataclass


class InstallError(Exception):
    """An unsafe or invalid package layout."""


@dataclass(frozen=True)
class Entry:
    relative: Path
    source: Path


def _absolute(path: Path) -> Path:
    return path if path.is_absolute() else (Path.cwd() / path)


def _is_link(path: Path) -> bool:
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def _check_path(path: Path, target: Path) -> None:
    """Check the target itself and every component under it."""
    current = target
    for part in (".", *path.relative_to(target).parts):
        current /= part
        if _is_link(current):
            raise InstallError(f"Refusing linked path: {current}")
        if current == target and current.exists() and not current.is_dir():
            raise InstallError(f"Target is not a directory: {target}")


def _scan_tree(root: Path, relative_root: Path) -> list[Entry]:
    """Collect regular files, rejecting symlinks anywhere in the source tree."""

    entries: list[Entry] = []

    def visit(directory: Path, relative_directory: Path) -> None:
        try:
            children = sorted(os.scandir(directory), key=lambda item: item.name)
        except OSError as exc:
            raise InstallError(
                f"Cannot read source directory {directory}: {exc}"
            ) from exc
        for child in children:
            child_path = Path(child.path)
            relative = relative_directory / child.name
            if _is_link(child_path):
                raise InstallError(
                    f"Refusing link in skill or agent tree: {child_path}"
                )
            if child.name in {".DS_Store", "__pycache__", "Thumbs.db"}:
                continue
            if child.is_dir(follow_symlinks=False):
                visit(child_path, relative)
            elif child.is_file(follow_symlinks=False):
                entries.append(Entry(relative, child_path))
            else:
                raise InstallError(f"Unsupported source entry: {child_path}")

    if _is_link(root) or not root.is_dir():
        raise InstallError(f"Missing or invalid source directory: {root}")
    visit(root, relative_root)
    return entries


def load_manifest(package_root: Path, skip_instructions: bool = False) -> list[Entry]:
    """Load the package files that may be installed."""

    package_root = _absolute(package_root)
    if _is_link(package_root) or not package_root.is_dir():
        raise InstallError(f"Missing package directory: {package_root}")
    entries: list[Entry] = []
    instructions = package_root / "CLAUDE.md"
    if not skip_instructions:
        if _is_link(instructions) or not instructions.is_file():
            raise InstallError(f"Missing or invalid package file: {instructions}")
        entries.append(Entry(Path("CLAUDE.md"), instructions))

    for directory_name in ("skills", "agents"):
        directory = package_root / directory_name
        if _is_link(directory) or not directory.is_dir():
            raise InstallError(f"Missing or invalid package directory: {directory}")
        items = _scan_tree(directory, Path(directory_name))
        if not items:
            raise InstallError(f"Empty package directory: {directory}")
        paths = {entry.relative for entry in items}
        for path in paths:
            if any(part.startswith(".") for part in path.parts) or path.suffix not in {
                ".md",
                ".py",
                ".txt",
            }:
                raise InstallError(f"Unexpected file in package: {path}")
            if directory_name == "agents":
                if len(path.parts) != 2 or path.suffix != ".md":
                    raise InstallError(f"Unexpected agent entry: {path}")
            elif (
                len(path.parts) < 3
                or Path("skills", path.parts[1], "SKILL.md") not in paths
            ):
                raise InstallError(f"Missing SKILL.md for {path}")
        entries.extend(items)
    return entries


def _same_file(source: Path, destination: Path) -> bool:
    try:
        return source.read_bytes() == destination.read_bytes()
    except OSError:
        return False


def _destination_state(target: Path, entry: Entry) -> str:
    destination = target / entry.relative
    _check_path(destination, target)
    for parent in destination.parents:
        if parent == target:
            break
        if parent.exists() and not parent.is_dir():
            return "conflict"
    if not destination.exists():
        return "missing"
    if not destination.is_file():
        return "conflict"
    return "same" if _same_file(entry.source, destination) else "different"


def states(target: Path, manifest: list[Entry]) -> list[tuple[Entry, str]]:
    return [(entry, _destination_state(target, entry)) for entry in manifest]


def skill_directory_conflicts(target: Path, manifest: list[Entry]) -> list[Path]:
    """Reject merging into a partially populated or extended skill directory."""

    source_files: dict[Path, set[Path]] = {}
    for entry in manifest:
        parts = entry.relative.parts
        if len(parts) >= 3 and parts[0] == "skills":
            skill_root = Path(parts[0]) / parts[1]
            source_files.setdefault(skill_root, set()).add(Path(*parts[2:]))
    conflicts: list[Path] = []
    for skill_root, expected_files in source_files.items():
        destination_root = target / skill_root
        _check_path(destination_root, target)
        if not destination_root.exists():
            continue
        if not destination_root.is_dir():
            conflicts.append(skill_root)
            continue
        found = {e.relative for e in _scan_tree(destination_root, Path("."))}
        if found != expected_files:
            conflicts.append(skill_root)
    return conflicts


def _print_plan(target: Path, results: list[tuple[Entry, str]], mode: str) -> None:
    print(f"Target: {target}")
    for entry, state in results:
        destination = target / entry.relative
        if mode == "check":
            label = {
                "same": "OK",
                "missing": "MISSING",
                "different": "DIFFERENT",
                "conflict": "CONFLICT",
            }[state]
        else:
            label = {
                "same": "UNCHANGED",
                "missing": "WOULD COPY",
                "different": "CONFLICT",
                "conflict": "CONFLICT",
            }[state]
        print(f"{label}: {destination}")


def install(target: Path, manifest: list[Entry], apply: bool) -> int:
    target = _absolute(target)
    _check_path(target, target)
    results = states(target, manifest)
    _print_plan(target, results, "apply" if apply else "preview")
    conflicts = [
        entry.relative for entry, state in results if state in {"different", "conflict"}
    ]
    skill_conflicts = skill_directory_conflicts(target, manifest)
    conflicts.extend(skill_conflicts)
    if conflicts:
        print("Refusing to apply because existing files conflict:", file=sys.stderr)
        for relative in conflicts:
            print(f"  {relative}", file=sys.stderr)
        return 2
    if not apply:
        return 0
    target.mkdir(parents=True, exist_ok=True)
    for entry, state in results:
        if state != "missing":
            continue
        destination = target / entry.relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        # Recheck immediately before writing in case a symlink appeared.
        _check_path(destination, target)
        try:
            with entry.source.open("rb") as source, destination.open("xb") as output:
                shutil.copyfileobj(source, output)
        except OSError as exc:
            raise InstallError(
                f"Cannot copy {entry.source} to {destination}: {exc}"
            ) from exc
        print(f"COPIED: {destination}")
    return 0


def check(target: Path, manifest: list[Entry]) -> int:
    target = _absolute(target)
    _check_path(target, target)
    results = states(target, manifest)
    _print_plan(target, results, "check")
    skill_conflicts = skill_directory_conflicts(target, manifest)
    for relative in skill_conflicts:
        print(f"CONFLICT: {target / relative}")
    return (
        0 if all(state == "same" for _, state in results) and not skill_conflicts else 1
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Preview or safely install the bundled Claude Code setup."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.home() / ".claude",
        help="Claude configuration directory (default: ~/.claude)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write missing files after a conflict-free preflight",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether all bundled files are installed",
    )
    parser.add_argument(
        "--skip-instructions", action="store_true", help="Do not install CLAUDE.md"
    )
    args = parser.parse_args(argv)
    if args.apply and args.check:
        parser.error("--apply and --check cannot be used together")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    package_root = Path(__file__).resolve().parent / "claude"
    try:
        manifest = load_manifest(package_root, args.skip_instructions)
        if args.check:
            return check(args.target, manifest)
        return install(args.target, manifest, args.apply)
    except (InstallError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
