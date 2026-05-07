"""Tests for readability scoring."""

import pytest
from llm_eval_healthcare.scoring.readability import score_readability


def test_score_readability_simple_text():
    """Test scoring simple grade-level text."""
    output = "Ask your doctor. Take the medicine. Rest and drink water."
    rubric = {
        "readability": {"max_grade_level": 8}
    }
    result = score_readability(output, rubric)
    assert result["score"] > 0
    assert "grade_level" in result


def test_score_readability_complex_text():
    """Test scoring complex text that exceeds max grade."""
    output = (
        "The investigator is not liable for any unexpected deleterious outcomes "
        "consequent to standard protocol deviations."
    )
    rubric = {
        "readability": {"max_grade_level": 8}
    }
    result = score_readability(output, rubric)
    assert result["grade_level"] > 8
    assert result["score"] < 1.0


def test_score_readability_no_rubric():
    """Test scoring with no readability rubric."""
    output = "Some text"
    result = score_readability(output, {})
    assert result["score"] == 1.0


def test_score_readability_grade_within_target():
    """Test that score is 1.0 when grade is within target."""
    output = "Take one pill each day. Ask your doctor if you feel sick."
    rubric = {
        "readability": {"max_grade_level": 10}
    }
    result = score_readability(output, rubric)
    assert result["score"] == 1.0
