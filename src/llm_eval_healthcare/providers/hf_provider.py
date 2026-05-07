"""HuggingFace text-generation-inference provider."""


class HFProvider:
    """HuggingFace TGI-compatible endpoint provider."""

    name: str = "hf"

    def __init__(self, endpoint_url: str, timeout: int = 30):
        """Initialize HF provider.

        Args:
            endpoint_url: Base URL of TGI endpoint.
            timeout: HTTP request timeout in seconds.
        """
        try:
            import httpx
        except ImportError:
            raise ImportError("httpx package required")

        self.endpoint_url = endpoint_url.rstrip("/")
        self.timeout = timeout
        self.client = httpx.Client(timeout=timeout)

    def complete(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate completion via TGI endpoint.

        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Generated text.
        """
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": max_tokens,
                "temperature": 0.7,
            },
        }

        response = self.client.post(
            f"{self.endpoint_url}/v1/text_generation",
            json=payload,
        )
        response.raise_for_status()
        result = response.json()

        if isinstance(result, list) and len(result) > 0:
            return result[0].get("generated_text", "")
        return result.get("generated_text", "")
