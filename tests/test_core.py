import json
from pathlib import Path

from construction_eval.core import evaluate_extraction, extract_document


def fixture():
    return json.loads((Path(__file__).parents[1] / "examples/drawing_fixture.json").read_text())


def test_baseline_extracts_fields_with_evidence():
    result = extract_document(fixture())
    assert result["fields"]["project_name"]["value"] == "Juniper Community Hall"
    assert result["fields"]["project_name"]["evidence"]["page"] == 1


def test_low_confidence_items_enter_review_queue():
    result = extract_document(fixture())
    assert [item["field"] for item in result["review_queue"]] == ["door_count"]


def test_quantity_evaluation_scores_exact_matches():
    result = evaluate_extraction(extract_document(fixture()), fixture()["ground_truth"])
    assert result["quantity_accuracy"] == 0.5
    assert result["field_accuracy"] == 1.0
