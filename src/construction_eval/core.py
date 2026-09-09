from __future__ import annotations

import re
from typing import Any


def _field(value: object, page: int, text: str, confidence: float) -> dict[str, Any]:
    return {
        "value": value,
        "confidence": confidence,
        "evidence": {"page": page, "text": text},
    }


def extract_document(document: dict[str, Any]) -> dict[str, Any]:
    page1 = document["pages"][0]["text"]
    page2 = document["pages"][1]["text"]
    project = re.search(r"PROJECT: ([^|]+)", page1)
    sheet = re.search(r"SHEET ([^ |]+)", page1)
    doors = [int(number) for number in re.findall(r"D\d+ x(\d+)", page1)]
    rooms = [int(number) for number in re.findall(r"(?:Meeting|Storage) (\d+)", page2)]
    fields = {
        "project_name": _field(project.group(1).strip() if project else None, 1, page1, 0.99),
        "sheet_number": _field(sheet.group(1) if sheet else None, 1, page1, 0.98),
        "door_count": _field(sum(doors), 1, page1, 0.72),
        "room_count": _field(sum(rooms), 2, page2, 0.94),
    }
    review = [
        {
            "field": name,
            "reason": "confidence_below_0.80",
            "confidence": item["confidence"],
            "evidence": item["evidence"],
        }
        for name, item in fields.items()
        if item["confidence"] < 0.8
    ]
    return {"document_id": document["document_id"], "fields": fields, "review_queue": review}


def evaluate_extraction(extracted: dict[str, Any], truth: dict[str, Any]) -> dict[str, Any]:
    fields = extracted["fields"]
    names = list(truth)
    quantity = [name for name in names if name.endswith("_count")]
    non_quantity = [name for name in names if name not in quantity]
    return {
        "field_accuracy": sum(fields[name]["value"] == truth[name] for name in non_quantity)
        / len(non_quantity),
        "quantity_accuracy": sum(fields[name]["value"] == truth[name] for name in quantity)
        / len(quantity),
        "quantity_errors": {name: fields[name]["value"] - truth[name] for name in quantity},
    }
