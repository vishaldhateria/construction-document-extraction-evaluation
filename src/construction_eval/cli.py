from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import evaluate_extraction, extract_document


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate synthetic document extraction")
    parser.add_argument("document", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    document = json.loads(args.document.read_text(encoding="utf-8"))
    extraction = extract_document(document)
    report = {
        "extraction": extraction,
        "evaluation": evaluate_extraction(extraction, document["ground_truth"]),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"review_queue={len(extraction['review_queue'])}: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
