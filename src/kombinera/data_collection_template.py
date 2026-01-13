from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

from .config import CATEGORIES, SEASONS, SCORE_KEYS


class OutfitDataCollector:
    @staticmethod
    def create_template() -> Dict[str, Any]:
        return {
            "user_id": "",
            "image_path": "",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "style_category": "",
            "season": [],
            "scores": {k: 0.0 for k in SCORE_KEYS},
            "notes": "",
            "tags": [],
            "items": {
                "top": {"type": "", "color": "", "pattern": ""},
                "bottom": {"type": "", "color": "", "pattern": ""},
                "shoes": {"type": "", "color": ""},
                "accessories": [],
            },
        }

    @staticmethod
    def validate(data: Dict[str, Any]) -> None:
        for k in ["user_id", "image_path", "style_category", "scores"]:
            if k not in data:
                raise ValueError(f"Missing required field: {k}")

        if not isinstance(data["user_id"], str) or not data["user_id"].strip():
            raise ValueError("user_id must be a non-empty string")

        if not isinstance(data["image_path"], str) or not data["image_path"].strip():
            raise ValueError("image_path must be a non-empty string")

        cat = data["style_category"]
        if cat not in CATEGORIES:
            raise ValueError(f"style_category must be one of {CATEGORIES}, got: {cat}")

        seasons: List[str] = data.get("season", [])
        if not isinstance(seasons, list):
            raise ValueError("season must be a list")
        for s in seasons:
            if s not in SEASONS:
                raise ValueError(f"Invalid season: {s}. Must be one of {SEASONS}")

        scores = data["scores"]
        if not isinstance(scores, dict):
            raise ValueError("scores must be a dict")
        for key in SCORE_KEYS:
            if key not in scores:
                raise ValueError(f"Missing score key: {key}")
            v = float(scores[key])
            if v < 0 or v > 10:
                raise ValueError(f"Score '{key}' must be in [0,10], got {v}")
