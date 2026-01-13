from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from kombinera.data_collection_template import OutfitDataCollector


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_jsonl", default="data/labels.jsonl")
    ap.add_argument("--out_csv", default="artifacts/processed.csv")
    args = ap.parse_args()

    in_path = Path(args.in_jsonl)
    if not in_path.exists():
        raise FileNotFoundError(f"Input not found: {in_path}")

    rows = []
    with in_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            OutfitDataCollector.validate(obj)
            s = obj["scores"]
            rows.append(
                {
                    "image_path": obj["image_path"],
                    "style_category": obj["style_category"],
                    "overall_style": float(s["overall_style"]),
                    "color_harmony": float(s["color_harmony"]),
                    "trend_alignment": float(s["trend_alignment"]),
                    "fit_quality": float(s["fit_quality"]),
                }
            )

    out_path = Path(args.out_csv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out_path, index=False)
    print(f"OK -> wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
