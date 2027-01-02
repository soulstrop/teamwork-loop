"""CLI entry point: dispatch to the DevFlow Boot TUI or the integrity verifier."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import catalogue as catalogue_module
from . import verify as verify_module
from .catalogue import CatalogueError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="teamwork-init",
        description=(
            "DevFlow Boot — Step 0 of teamwork-loop: hydrate the template set into a new project."
        ),
    )
    parser.add_argument(
        "--framework",
        type=Path,
        default=None,
        help="the framework checkout (default: found upwards from here, or $TEAMWORK_FRAMEWORK)",
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="wizard",
        choices=["wizard", "verify"],
        help=(
            "run the DevFlow Boot TUI (default), or verify that every anchor "
            "and parsed table still resolves"
        ),
    )
    arguments = parser.parse_args(argv)

    try:
        catalogue = catalogue_module.load(arguments.framework)
    except CatalogueError as failure:
        print(f"teamwork-init: {failure}", file=sys.stderr)
        return 2

    if arguments.command == "verify":
        return verify_module.run(catalogue)

    from .app import run  # imported late: `verify` must run without a terminal

    run(catalogue)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
