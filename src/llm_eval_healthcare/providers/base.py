"""Base provider protocol."""

from typing import Protocol


class Provider(Protocol):
    """Protocol for LLM providers."""

    name: str

    def complete(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate completion for prompt.

        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Generated text.
        """
        ...
