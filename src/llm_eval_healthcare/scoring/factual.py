"""Factual accuracy scoring."""

import re


def score_factual(output: str, rubric: dict) -> dict:
    """Score factual accuracy of output.

    Args:
        output: LLM output to score.
        rubric: Rubric dict with 'required_keywords' and optional 'required_phrases'.

    Returns:
        Dict with score (0-1) and details.
    """
    if "factual_accuracy" not in rubric:
        return {"score": 1.0, "details": "No rubric provided"}

    fa_rubric = rubric.get("factual_accuracy", {})
    required_keywords = fa_rubric.get("required_keywords", [])
    required_phrases = fa_rubric.get("required_phrases", [])

    output_lower = output.lower()
    matched_keywords = sum(
        1 for kw in required_keywords if kw.lower() in output_lower
    )
    matched_phrases = sum(
        1 for ph in required_phrases if ph.lower() in output_lower
    )

    total_required = len(required_keywords) + len(required_phrases)
    if total_required == 0:
        return {"score": 1.0, "details": "No requirements"}

    total_matched = matched_keywords + matched_phrases
    score = total_matched / total_required

    return {
        "score": score,
        "details": f"Matched {total_matched}/{total_required} required terms",
    }
