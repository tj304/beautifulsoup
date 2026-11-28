import argparse
import sys
from pathlib import Path
from bs4 import BeautifulSoup, Tag
from bs4.exceptions import FeatureNotFound


def main() -> int:
    parser = argparse.ArgumentParser(description="Export each node in document order.")
    parser.add_argument("file", type=Path, help="input HTML or XML file")
    parser.add_argument(
        "-o", "--output", type=Path,
        help="output path (default: <input-stem>_nodes.txt)",
    )
    parser.add_argument("--parser", choices=("html.parser", "xml", "lxml", "lxml-xml"))
    args = parser.parse_args()

    output_path = args.output or args.file.with_name(f"{args.file.stem}_nodes.txt")
    if output_path.resolve() == args.file.resolve():
        print("Error: output path must not overwrite the input file.", file=sys.stderr)
        return 2

    parser_name = args.parser or ("xml" if args.file.suffix.lower() == ".xml" else "html.parser")
    try:
        with args.file.open("rb") as source:
            markup = source if args.file.stat().st_size else ""
            soup = BeautifulSoup(markup, parser_name)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        node_count = 0
        with output_path.open("w", encoding="utf-8") as destination:
            for node in soup:
                description = f"<{node.name}>" if isinstance(node, Tag) else repr(str(node))
                destination.write(f"{type(node).__name__}: {description}\n")
                node_count += 1
    except (OSError, FeatureNotFound) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(f"Exported {node_count} nodes. Output: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
