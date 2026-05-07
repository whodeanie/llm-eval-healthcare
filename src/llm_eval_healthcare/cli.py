"""CLI for LLM evaluation."""

import click
from llm_eval_healthcare.runner import EvalRunner
from llm_eval_healthcare.providers.mock_provider import MockProvider


@click.command()
@click.option(
    "--provider",
    type=click.Choice(["mock", "openai", "anthropic", "hf"]),
    default="mock",
    help="LLM provider to use",
)
@click.option(
    "--model",
    default="gpt-4",
    help="Model name for OpenAI/Anthropic providers",
)
@click.option(
    "--endpoint",
    default="http://localhost:8000",
    help="HuggingFace TGI endpoint URL",
)
@click.option(
    "--csv",
    "csv_output",
    default=None,
    help="Path to write CSV report",
)
@click.option(
    "--json",
    "json_output",
    default=None,
    help="Path to write JSON report",
)
@click.option(
    "--report",
    "html_output",
    default=None,
    help="Path to write HTML report",
)
def main(provider: str, model: str, endpoint: str, csv_output: str, json_output: str, html_output: str) -> None:
    """Run LLM evaluation suite.

    Example:
        python -m llm_eval_healthcare run --provider mock --report report.html
    """
    click.echo("LLM Evaluation Suite for Healthcare Adjacent Prompts")
    click.echo("=" * 50)

    if provider == "mock":
        llm_provider = MockProvider()
    elif provider == "openai":
        from llm_eval_healthcare.providers.openai_provider import OpenAIProvider
        llm_provider = OpenAIProvider(model=model)
    elif provider == "anthropic":
        from llm_eval_healthcare.providers.anthropic_provider import AnthropicProvider
        llm_provider = AnthropicProvider(model=model)
    elif provider == "hf":
        from llm_eval_healthcare.providers.hf_provider import HFProvider
        llm_provider = HFProvider(endpoint_url=endpoint)
    else:
        click.echo(f"Unknown provider: {provider}")
        return

    click.echo(f"Provider: {llm_provider.name}")

    runner = EvalRunner(llm_provider)

    click.echo("Running evaluation suite...")
    results = runner.run(
        csv_output=csv_output,
        json_output=json_output,
        html_output=html_output,
    )

    passed = sum(1 for r in results if r.get("overall_pass", False))
    total = len(results)

    click.echo(f"\nResults: {passed}/{total} prompts passed")

    if csv_output:
        click.echo(f"CSV report: {csv_output}")
    if json_output:
        click.echo(f"JSON report: {json_output}")
    if html_output:
        click.echo(f"HTML report: {html_output}")


if __name__ == "__main__":
    main()
