import argparse
import json
from pathlib import Path

REQUIRED_TOP_LEVEL = {"title", "format", "scenes"}

def validate_project(path: Path) -> int:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not read project JSON: {exc}")
        return 2

    missing = REQUIRED_TOP_LEVEL - data.keys()
    if missing:
        print("Invalid project: missing " + ", ".join(sorted(missing)))
        return 1
    if not isinstance(data["scenes"], list) or not data["scenes"]:
        print("Invalid project: 'scenes' must be a non-empty list.")
        return 1

    print(f"Valid project: {data['title']} ({len(data['scenes'])} scenes)")
    return 0

def main() -> None:
    parser = argparse.ArgumentParser(description="AI Video Production Engine utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="Validate a project specification")
    validate.add_argument("project", type=Path)
    args = parser.parse_args()
    if args.command == "validate":
        raise SystemExit(validate_project(args.project))

if __name__ == "__main__":
    main()
