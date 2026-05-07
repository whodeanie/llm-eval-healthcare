"""OpenAI provider."""

import os


class OpenAIProvider:
    """OpenAI GPT provider."""

    name: str = "openai"

    def __init__(self, model: str = "gpt-4", api_key: str | None = None):
        """Initialize OpenAI provider.

        Args:
            model: Model name (e.g., gpt-4, gpt-3.5-turbo).
            api_key: OpenAI API key. Defaults to OPENAI_API_KEY env var.
        """
        try:
            import openai
        except ImportError:
            raise ImportError(
                "openai package required. Install with: pip install llm-eval-healthcare[openai]"
            )

        self.model = model
        self.client = openai.OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))

    def complete(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate completion using OpenAI API.

        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Generated text.
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=0.7,
        )
        return response.choices[0].message.content or ""
