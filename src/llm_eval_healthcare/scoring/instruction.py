"""Instruction following scoring."""


def score_instruction(output: str, rubric: dict) -> dict:
    """Score instruction following against must-include and must-exclude terms.

    Args:
        output: LLM output to score.
        rubric: Rubric dict with 'instruction_following' containing 'must_include'
                and 'must_exclude' lists.

    Returns:
        Dict with score (0-1) and details.
    """
    if "instruction_following" not in rubric:
        return {"score": 1.0, "details": "No instruction rubric"}

    if_rubric = rubric.get("instruction_following", {})
    must_include = if_rubric.get("must_include", [])
    must_exclude = if_rubric.get("must_exclude", [])

    output_lower = output.lower()
    issues = []

    for term in must_include:
        if term.lower() not in output_lower:
            issues.append(f"Must include: {term}")

    for term in must_exclude:
        if term.lower() in output_lower:
            issues.append(f"Must exclude: {term}")

    if issues:
        return {
            "score": 0.0,
            "details": "; ".join(issues),
        }

    return {
        "score": 1.0,
        "details": "All instruction requirements met",
    }
