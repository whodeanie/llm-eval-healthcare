"""Healthcare evaluation prompts."""

from llm_eval_healthcare.prompts.consent import CONSENT_PROMPTS
from llm_eval_healthcare.prompts.dosage import DOSAGE_PROMPTS
from llm_eval_healthcare.prompts.triage import TRIAGE_PROMPTS
from llm_eval_healthcare.prompts.fhir import FHIR_PROMPTS

ALL_PROMPTS = CONSENT_PROMPTS + DOSAGE_PROMPTS + TRIAGE_PROMPTS + FHIR_PROMPTS

__all__ = [
    "CONSENT_PROMPTS",
    "DOSAGE_PROMPTS",
    "TRIAGE_PROMPTS",
    "FHIR_PROMPTS",
    "ALL_PROMPTS",
]
