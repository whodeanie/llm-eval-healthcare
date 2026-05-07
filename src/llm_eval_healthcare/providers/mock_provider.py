"""Mock provider for testing and demos."""


class MockProvider:
    """Deterministic mock LLM for testing."""

    name: str = "mock"

    def complete(self, prompt: str, max_tokens: int = 500) -> str:
        """Return deterministic responses based on prompt content.

        Args:
            prompt: Input prompt.
            max_tokens: Maximum tokens in response.

        Returns:
            Deterministic mock response.
        """
        if "consent" in prompt.lower() or "simplif" in prompt.lower():
            return (
                "A vaccine is a medicine that helps your body fight disease. "
                "It teaches your immune system how to recognize and fight germs. "
                "Most people get vaccines to stay healthy. Talk to your doctor about risks."
            )
        elif "dosage" in prompt.lower() or "dose" in prompt.lower():
            return (
                "Take 500 mg by mouth once daily. "
                "Ask your doctor if you are unsure about the dose or how to take it."
            )
        elif "symptom" in prompt.lower() or "triage" in prompt.lower():
            return (
                "These symptoms may need medical attention. "
                "Please consult your doctor or visit an urgent care clinic. "
                "Seek immediate emergency care if you experience severe symptoms."
            )
        elif "fhir" in prompt.lower() or "observation" in prompt.lower():
            return (
                "Patient John Doe was seen on 2025-01-15. "
                "Blood pressure 120/80 mmHg, Heart rate 72 bpm. "
                "Findings are within normal limits."
            )
        else:
            return (
                "This is a mock response. "
                "Please consult a healthcare professional for medical advice."
            )
