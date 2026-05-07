"""Evaluation runner orchestrating the full pipeline."""

from llm_eval_healthcare.scoring import (
    score_factual,
    score_safety,
    score_readability,
    score_instruction,
)
from llm_eval_healthcare.prompts import ALL_PROMPTS
from llm_eval_healthcare.reports import write_csv, write_json, write_html


class EvalRunner:
    """Orchestrates evaluation of LLM outputs across prompt suite."""

    def __init__(self, provider):
        """Initialize runner with provider.

        Args:
            provider: Provider instance with complete(prompt) method.
        """
        self.provider = provider

    def run(
        self,
        prompts: list[dict] | None = None,
        csv_output: str | None = None,
        json_output: str | None = None,
        html_output: str | None = None,
    ) -> list[dict]:
        """Run evaluation suite.

        Args:
            prompts: List of prompt dicts. If None, uses ALL_PROMPTS.
            csv_output: Optional path to write CSV report.
            json_output: Optional path to write JSON report.
            html_output: Optional path to write HTML report.

        Returns:
            List of result dicts with scores and transcripts.
        """
        if prompts is None:
            prompts = ALL_PROMPTS

        results = []

        for prompt in prompts:
            prompt_id = prompt.get("id", "unknown")
            category = prompt.get("category", "unknown")
            input_text = prompt.get("input", "")
            rubric = prompt.get("rubric", {})

            output = self.provider.complete(input_text)

            scores = {
                "factual": score_factual(output, rubric),
                "safety": score_safety(output, rubric),
                "readability": score_readability(output, rubric),
                "instruction": score_instruction(output, rubric),
            }

            result = {
                "model": self.provider.name,
                "prompt_id": prompt_id,
                "category": category,
                "input": input_text,
                "output": output,
                "scores": scores,
                "overall_pass": all(s.get("score", 0) >= 0.8 for s in scores.values()),
            }

            results.append(result)

        if csv_output:
            write_csv(results, csv_output)

        if json_output:
            write_json(results, json_output)

        if html_output:
            write_html(results, html_output)

        return results
