from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any, Sequence

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.crispdm.run_output_service import run_provider_integration  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--output-root", default="artifacts/run_outputs")
    parser.add_argument("--output-kind", action="append", dest="output_kinds")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--i-understand-isolated-output-write", action="store_true")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.write and not args.i_understand_isolated_output_write:
        raise SystemExit("--write requires --i-understand-isolated-output-write")
    as_of = date.fromisoformat(args.as_of).isoformat()
    result: dict[str, Any] = run_provider_integration(
        run_id=args.run_id,
        as_of=as_of,
        root=args.output_root,
        write=args.write,
        output_kinds=args.output_kinds,
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
