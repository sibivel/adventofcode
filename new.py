import argparse
from pathlib import Path
import sys

RUN_TEMPLATE = """import sys
inputs = [line.strip() for line in sys.stdin]
"""

FILES = {
    "run1.py": RUN_TEMPLATE,
    "run2.py": RUN_TEMPLATE,
    "input.txt": "",
    "example.txt": "",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new Advent of Code day directory with starter files."
    )
    parser.add_argument("year", type=int, help="Advent of Code year (e.g. 2026)")
    parser.add_argument("day", type=int, help="Advent of Code day (e.g. 2)")
    parser.add_argument(
        "-f", "--force", action="store_true", help="Overwrite starter files if they already exist"
    )
    args = parser.parse_args()

    if args.year <= 0:
        print("Error: Year must be a positive integer.", file=sys.stderr)
        return 1
    if args.day <= 0:
        print("Error: Day must be a positive integer.", file=sys.stderr)
        return 1

    repo_dir = Path(__file__).resolve().parent
    day_dir = repo_dir / str(args.year) / str(args.day)

    existing = [name for name in FILES if (day_dir / name).exists()]
    if existing and not args.force:
        print(
            f"Error: {args.year}/{args.day} already contains {', '.join(existing)} "
            "(use --force to overwrite).",
            file=sys.stderr,
        )
        return 1

    day_dir.mkdir(parents=True, exist_ok=True)
    for name, content in FILES.items():
        (day_dir / name).write_text(content, encoding="utf-8")

    print(f"Created {args.year}/{args.day}: {', '.join(FILES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
