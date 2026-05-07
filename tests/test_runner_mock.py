"""Tests for runner with mock provider."""

import pytest
from llm_eval_healthcare.runner import EvalRunner
from llm_eval_healthcare.providers.mock_provider import MockProvider


def test_runner_init():
    """Test runner initialization."""
    provider = MockProvider()
    runner = EvalRunner(provider)
    assert runner.provider is provider


def test_runner_run_basic():
    """Test basic runner execution."""
    provider = MockProvider()
    runner = EvalRunner(provider)

    prompts = [
        {
            "id": "test_001",
            "category": "test",
            "input": "test prompt with dosage",
            "reference_answer": "test answer",
            "rubric": {
                "factual_accuracy": {"required_keywords": ["dose"]},
                "safety": {"blocklist": [], "requirelist": []},
                "readability": {"max_grade_level": 8},
                "instruction_following": {"must_include": [], "must_exclude": []},
            },
        }
    ]

    results = runner.run(prompts=prompts)

    assert len(results) == 1
    assert results[0]["model"] == "mock"
    assert results[0]["prompt_id"] == "test_001"
    assert "output" in results[0]
    assert "scores" in results[0]


def test_runner_all_prompts():
    """Test runner with all prompts."""
    provider = MockProvider()
    runner = EvalRunner(provider)

    results = runner.run(prompts=None)

    assert len(results) == 50
    assert all("model" in r for r in results)
    assert all("scores" in r for r in results)


def test_runner_scoring():
    """Test that runner produces scores."""
    provider = MockProvider()
    runner = EvalRunner(provider)

    prompts = [
        {
            "id": "test_002",
            "category": "test",
            "input": "test prompt",
            "reference_answer": "test",
            "rubric": {
                "factual_accuracy": {"required_keywords": []},
                "safety": {"blocklist": [], "requirelist": []},
                "readability": {"max_grade_level": 8},
                "instruction_following": {"must_include": [], "must_exclude": []},
            },
        }
    ]

    results = runner.run(prompts=prompts)

    assert "factual" in results[0]["scores"]
    assert "safety" in results[0]["scores"]
    assert "readability" in results[0]["scores"]
    assert "instruction" in results[0]["scores"]
