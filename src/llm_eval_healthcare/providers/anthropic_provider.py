"""Anthropic provider."""

import os


class AnthropicProvider:
    """Anthropic Claude provider."""

    name: str = "anthropic"

    def __init__(self, model: str = "claude-3-opus-20240229", api_key: str | None = None):
        """Initialize Anthropic provider.

        Args:
            model: Model name (e.g., claude-3-opus-20240229).
            api_key: Anthropic API key. Defaults to ANTHROPIC_API_KEY env var.
        """
        try:
            import anthropic
        except ImportError:
            raise ImportError(
                "anthropic package required. Install with: pip install llm-eval-healthcare[anthropic]"
            )

        self.model = model
        self.client = anthropic.Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))

    def complete(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate completion using Anthropic API.

        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Generated text.
        """
        message = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text
