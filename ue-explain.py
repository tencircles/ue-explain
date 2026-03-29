#!/usr/bin/env python3
"""ue-explain: quick reference for UE5 classes."""

import argparse
import sys
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"


def search_classes(query: str) -> list[str]:
    """Find class files matching a query."""
    query_lower = query.lower()
    matches = []
    for f in sorted(DOCS_DIR.glob("*.md")):
        name = f.stem
        if query_lower in name.lower():
            matches.append(name)
    return matches


def show_class(name: str):
    """Print the markdown entry for a class."""
    # Try exact match first
    path = DOCS_DIR / f"{name}.md"
    if not path.exists():
        # Try case-insensitive search
        for f in DOCS_DIR.glob("*.md"):
            if f.stem.lower() == name.lower():
                path = f
                break
    if not path.exists():
        matches = search_classes(name)
        if matches:
            print(f"Class '{name}' not found. Did you mean:")
            for m in matches[:10]:
                print(f"  {m}")
        else:
            print(f"Class '{name}' not found.")
        sys.exit(1)

    print(path.read_text())


def main():
    parser = argparse.ArgumentParser(
        prog="ue-explain",
        description="Quick reference for UE5 classes",
    )
    parser.add_argument("class_name", nargs="?", help="Class name (e.g. ACharacter, UActorComponent)")
    parser.add_argument("--search", "-s", help="Search classes by name substring")
    parser.add_argument("--list", "-l", action="store_true", help="List all classes")
    parser.add_argument("--stats", action="store_true", help="Show database stats")

    args = parser.parse_args()

    if not DOCS_DIR.exists():
        print("Error: docs/ directory not found. Run parse_headers.py first.")
        sys.exit(1)

    if args.stats:
        count = len(list(DOCS_DIR.glob("*.md")))
        total_size = sum(f.stat().st_size for f in DOCS_DIR.glob("*.md"))
        print(f"Classes: {count}")
        print(f"Total size: {total_size // 1024}KB")
        sys.exit(0)

    if args.list:
        classes = sorted(f.stem for f in DOCS_DIR.glob("*.md"))
        for c in classes:
            print(c)
        print(f"\n{len(classes)} classes")
        sys.exit(0)

    if args.search:
        matches = search_classes(args.search)
        if not matches:
            print(f"No classes matching '{args.search}'")
            sys.exit(1)
        for m in matches:
            print(m)
        print(f"\n{len(matches)} matches")
        sys.exit(0)

    if not args.class_name:
        parser.print_help()
        sys.exit(0)

    show_class(args.class_name)


if __name__ == "__main__":
    main()
