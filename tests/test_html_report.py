"""Tests for HTML report writer."""

import tempfile
from pathlib import Path
from llm_eval_healthcare.reports.html_writer import write_html


def test_write_html_creates_file():
    """Test that write_html creates a file."""
    results = [
        {
            "model": "mock",
            "prompt_id": "test_001",
            "category": "test",
            "output": "test output",
            "scores": {
                "factual": {"score": 0.9},
                "safety": {"score": 0.8},
                "readability": {"score": 0.85},
                "instruction": {"score": 1.0},
            },
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "report.html"
        write_html(results, str(output_path))

        assert output_path.exists()
        content = output_path.read_text()
        assert "<!DOCTYPE html>" in content
        assert "mock" in content
        assert "test_001" in content


def test_write_html_contains_table():
    """Test that HTML contains results table."""
    results = [
        {
            "model": "model1",
            "prompt_id": "p1",
            "category": "cat1",
            "output": "out1",
            "scores": {
                "factual": {"score": 1.0},
                "safety": {"score": 1.0},
                "readability": {"score": 1.0},
                "instruction": {"score": 1.0},
            },
        },
        {
            "model": "model2",
            "prompt_id": "p2",
            "category": "cat2",
            "output": "out2",
            "scores": {
                "factual": {"score": 0.5},
                "safety": {"score": 0.5},
                "readability": {"score": 0.5},
                "instruction": {"score": 0.5},
            },
        },
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "report.html"
        write_html(results, str(output_path))

        content = output_path.read_text()
        assert "<table>" in content
        assert "model1" in content
        assert "model2" in content


def test_write_html_empty_results():
    """Test write_html with empty results."""
    results = []

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "report.html"
        write_html(results, str(output_path))

        assert output_path.exists()
        content = output_path.read_text()
        assert "<!DOCTYPE html>" in content
