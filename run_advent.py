#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"


def enable_windows_ansi() -> None:
    """Enable ANSI escape sequences in legacy Windows consoles."""
    if os.name != "nt":
        return
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        for handle_id in (-11, -12):  # STD_OUTPUT_HANDLE, STD_ERROR_HANDLE
            handle = kernel32.GetStdHandle(handle_id)
            mode = ctypes.c_ulong()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


def colorize(text: str, color: str, stream=sys.stdout) -> str:
    if os.environ.get("NO_COLOR") or (not stream.isatty() and not os.environ.get("FORCE_COLOR")):
        return text
    return f"{color}{text}{RESET}"


def resolve_input_path(script_path: Path, example: bool, custom_input: str | None) -> Path:
    if custom_input:
        candidate = Path(custom_input)
        return candidate if candidate.is_file() else script_path.parent / candidate
    filename = "example.txt" if example else "input.txt"
    return script_path.parent / filename


def main() -> int:
    enable_windows_ansi()

    parser = argparse.ArgumentParser(description="Run and time an Advent of Code Python script.")
    parser.add_argument("file", help="The Python file to run (e.g. 2026/1/run1.py)")

    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument(
        "-e",
        "--example",
        action="store_true",
        help="Use example.txt in the script's folder instead of input.txt",
    )
    input_group.add_argument(
        "-i",
        "--input",
        help="Custom input filename (in the script's folder) or path",
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=None,
        help="Optional timeout in seconds (no timeout by default)",
    )
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.is_file():
        print(colorize(f"Error: File '{args.file}' not found.", RED, stream=sys.stderr), file=sys.stderr)
        return 1

    input_path = resolve_input_path(file_path, args.example, args.input)
    if not input_path.is_file():
        print(colorize(f"Error: Input file '{input_path}' not found.", RED, stream=sys.stderr), file=sys.stderr)
        return 1

    timeout = args.timeout if (args.timeout is not None and args.timeout > 0) else None

    print(colorize(f"Running {file_path} < {input_path}...", CYAN))
    print("-" * 50, flush=True)

    timed_out = False
    start = time.perf_counter()
    try:
        with input_path.open("rb") as stdin_file:
            result = subprocess.run([sys.executable, str(file_path)], stdin=stdin_file, timeout=timeout)
            returncode = result.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        returncode = 124
    except KeyboardInterrupt:
        print()
        returncode = 130
    elapsed = time.perf_counter() - start

    print("-" * 50, flush=True)
    if timed_out:
        print(
            colorize(
                f"Timed out after {args.timeout:g} seconds (Execution Time: {elapsed:.6f} seconds)",
                RED,
                stream=sys.stderr,
            ),
            file=sys.stderr,
        )
    else:
        print(colorize(f"Execution Time: {elapsed:.6f} seconds", GREEN))
    return returncode


if __name__ == "__main__":
    sys.exit(main())
