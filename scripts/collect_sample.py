from __future__ import annotations

import argparse
import json
from pathlib import Path

from kombinera.data_collection_template import OutfitDataCollector


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/labels.jsonl")
    ap.add_argument("--user", default="u001")
    ap.add_argument("--image", required=True)
    ap.add_argument("--category", required=True)
    ap.add_argument("--overall", type=float, required=True)
    ap.add_argument("--color", type=float, required=True)
    ap.add_argument("--trend", type=float, default=0.0)
    ap.add_argument("--fit", type=float, default=0.0)
    ap.add_argument("--season", action="append", default=[])
    ap.add_argument("--notes", default="")
    args = ap.parse_args()

    rec = OutfitDataCollector.create_template()
    rec["user_id"] = args.user
    rec["image_path"] = args.image
    rec["style_category"] = args.category
    rec["season"] = args.season
    rec["notes"] = args.notes
    rec["scores"]["overall_style"] = args.overall
    rec["scores"]["color_harmony"] = args.color
    rec["scores"]["trend_alignment"] = args.trend
    rec["scores"]["fit_quality"] = args.fit

    OutfitDataCollector.validate(rec)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"OK -> appended to {out_path}")


if __name__ == "__main__":
    main()
