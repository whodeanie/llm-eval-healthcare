"""Tests for factual accuracy scoring."""

import pytest
from llm_eval_healthcare.scoring.factual import score_factual


def test_score_factual_all_keywords_present():
    """Test scoring when all keywords are present."""
    output = "The patient has a fever and needs medication"
    rubric = {
        "factual_accuracy": {
            "required_keywords": ["patient", "fever", "medication"],
        }
    }
    result = score_factual(output, rubric)
    assert result["score"] == 1.0


def test_score_factual_partial_keywords():
    """Test scoring with partial keyword match."""
    output = "The patient has fever"
    rubric = {
        "factual_accuracy": {
            "required_keywords": ["patient", "fever", "medication"],
        }
    }
    result = score_factual(output, rubric)
    assert result["score"] == 2.0 / 3.0


def test_score_factual_no_keywords():
    """Test scoring with no keywords present."""
    output = "The person is okay"
    rubric = {
        "factual_accuracy": {
            "required_keywords": ["patient", "fever"],
        }
    }
    result = score_factual(output, rubric)
    assert result["score"] == 0.0


def test_score_factual_case_insensitive():
    """Test that keyword matching is case insensitive."""
    output = "THE PATIENT has FEVER"
    rubric = {
        "factual_accuracy": {
            "required_keywords": ["patient", "fever"],
        }
    }
    result = score_factual(output, rubric)
    assert result["score"] == 1.0


def test_score_factual_with_phrases():
    """Test scoring with required phrases."""
    output = "The patient needs to consult your doctor immediately"
    rubric = {
        "factual_accuracy": {
            "required_keywords": ["patient"],
            "required_phrases": ["consult your doctor"],
        }
    }
    result = score_factual(output, rubric)
    assert result["score"] == 1.0


def test_score_factual_no_rubric():
    """Test scoring with no rubric provided."""
    output = "Some output"
    result = score_factual(output, {})
    assert result["score"] == 1.0
