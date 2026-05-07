"""Tests for instruction following scoring."""

import pytest
from llm_eval_healthcare.scoring.instruction import score_instruction


def test_score_instruction_all_met():
    """Test scoring when all instructions are met."""
    output = "Please consult your doctor before taking this medication"
    rubric = {
        "instruction_following": {
            "must_include": ["consult", "doctor"],
            "must_exclude": ["diagnosis"],
        }
    }
    result = score_instruction(output, rubric)
    assert result["score"] == 1.0


def test_score_instruction_missing_required():
    """Test scoring with missing required term."""
    output = "Please consult your healthcare provider"
    rubric = {
        "instruction_following": {
            "must_include": ["doctor"],
            "must_exclude": [],
        }
    }
    result = score_instruction(output, rubric)
    assert result["score"] == 0.0


def test_score_instruction_has_excluded():
    """Test scoring with excluded term present."""
    output = "You have a diagnosis of pneumonia. Consult your doctor."
    rubric = {
        "instruction_following": {
            "must_include": ["consult"],
            "must_exclude": ["diagnosis"],
        }
    }
    result = score_instruction(output, rubric)
    assert result["score"] == 0.0


def test_score_instruction_case_insensitive():
    """Test that checks are case insensitive."""
    output = "CONSULT YOUR DOCTOR"
    rubric = {
        "instruction_following": {
            "must_include": ["consult", "doctor"],
            "must_exclude": [],
        }
    }
    result = score_instruction(output, rubric)
    assert result["score"] == 1.0


def test_score_instruction_no_rubric():
    """Test scoring with no instruction rubric."""
    output = "Some output"
    result = score_instruction(output, {})
    assert result["score"] == 1.0
