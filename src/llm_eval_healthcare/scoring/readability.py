"""Readability scoring using Flesch Kincaid."""


def score_readability(output: str, rubric: dict) -> dict:
    """Score readability using Flesch Kincaid grade level.

    Args:
        output: LLM output to score.
        rubric: Rubric dict with 'readability' key containing 'max_grade_level'.

    Returns:
        Dict with score, grade level, and details.
    """
    try:
        import textstat
    except ImportError:
        return {
            "score": 0.5,
            "details": "textstat not available",
        }

    if "readability" not in rubric:
        return {"score": 1.0, "details": "No readability rubric"}

    max_grade = rubric.get("readability", {}).get("max_grade_level", 8)
    grade_level = textstat.flesch_kincaid_grade(output)

    if grade_level <= max_grade:
        score = 1.0
    else:
        excess = grade_level - max_grade
        score = max(0.0, 1.0 - (excess * 0.1))

    return {
        "score": score,
        "grade_level": round(grade_level, 1),
        "max_grade": max_grade,
        "details": f"Grade {grade_level:.1f} (target <= {max_grade})",
    }
