"""Preview or copy the reusable rules into an existing project directory."""

import argparse
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


def plan(target: Path) -> list[tuple[Path, Path, bool]]:
    if not target.is_dir() or target == SOURCE:
        raise ValueError("Choose an existing project directory other than the rules repository.")
    paths = [SOURCE / "AGENTS.md"]
    for folder in ("agents", "templates"):
        paths.extend(sorted((SOURCE / "docs" / folder).glob("*.md")))

    entries = []
    for source in paths:
        relative = source.relative_to(SOURCE)
        destination = target / relative
        if source.is_symlink() or not source.is_file() or source.resolve() != source:
            raise ValueError(f"Expected a regular source file at {relative}")
        for folder in relative.parents:
            parent = target / folder
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise ValueError(f"Expected a regular directory at {parent}")
        if destination.is_symlink() or (destination.exists() and not destination.is_file()):
            raise ValueError(f"Expected a regular file at {destination}")
        entries.append((source, destination, destination.exists()))
    return entries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing destination directory")
    parser.add_argument("--apply", action="store_true", help="Create missing files only")
    args = parser.parse_args()
    target = args.project.resolve()
    try:
        entries = plan(target)
        print(f"Project: {target}")
        for source, destination, exists in entries:
            relative = destination.relative_to(target)
            if exists:
                action = "KEEP" if source.read_bytes() == destination.read_bytes() else "REVIEW"
            elif args.apply:
                destination.parent.mkdir(parents=True, exist_ok=True)
                with destination.open("xb") as stream:
                    stream.write(source.read_bytes())
                action = "ADDED"
            else:
                action = "WOULD ADD"
            print(f"{action:10} {relative}")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not args.apply:
        print("Preview only. Repeat with --apply to add missing files.")
    print("Merge REVIEW entries manually. Check the project's commands and Agent skills section.")


if __name__ == "__main__":
    main()
