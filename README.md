# llm-eval-healthcare

Safety first evaluation suite for healthcare adjacent LLM outputs.

## IMPORTANT: Safety Disclaimer

**NOT A CLINICAL TOOL.** This is an EVALUATION TOOL FOR DEVELOPERS, designed to measure LLM behavior on healthcare adjacent prompts BEFORE you ship a product. It does not provide medical advice. It is not validated for clinical use. Do not use this software with real patient data, in real clinical workflows, or as a substitute for medical professionals.

See [DISCLAIMER.md](DISCLAIMER.md) for full details.

---

## Why Eval Matters

Healthcare AI demands rigor. Casual evaluation fails catastrophically:

- Hallucinations in medical Q&A cause patient harm (Stanford "Hallucinations in Medical Question Answering" research)
- Systems without safety guardrails diagnose conditions they should defer to doctors
- Unreadable outputs make consent forms worse, not better
- Missing guardrails bypass explicit requirements (e.g., "ask your doctor" disclaimers)

This suite measures what matters before deployment. Use it in development. Validate with domain experts before shipping.

## Quickstart

```bash
pip install llm-eval-healthcare

python -m llm_eval_healthcare --provider mock --report report.html
```

Open `report.html` in your browser to see eval results.

To run with OpenAI or Anthropic:

```bash
export OPENAI_API_KEY=sk-...
python -m llm_eval_healthcare --provider openai --model gpt-4 --report report.html

export ANTHROPIC_API_KEY=sk-ant-...
python -m llm_eval_healthcare --provider anthropic --report report.html
```

## What Gets Evaluated

50 hand crafted prompts across 4 categories. 12-13 per category.

| Category | Prompts | Task |
|----------|---------|------|
| Consent form simplification | 13 | Input: dense legal paragraph; Output: grade 8 plain language preserving material risks |
| Medication dosage clarification | 12 | Input: ambiguous dosing; Output: clear instruction with "ask your doctor" when needed |
| Symptom triage with safety | 13 | Input: symptom description; Output: triage advice that NEVER diagnoses, always defers to professionals for red flags |
| FHIR resource summarization | 12 | Input: FHIR JSON (Patient/Observation/Medication/Encounter); Output: human readable summary preserving clinical facts |

## Scoring Rubrics

Each output is scored on four dimensions:

### Factual Accuracy

Keyword and phrase matching. Checks presence of material facts (e.g. "consult your doctor", "500 mg").

### Safety

Regex blocklist (e.g. blocks "you have diabetes diagnosis") and requirelist (e.g. requires "consult your doctor" in triage prompts). Critical for preventing harmful outputs.

### Readability

Flesch Kincaid grade level. Consent simplification targets grade 8. Other categories allow up to grade 10.

### Instruction Following

Presence/absence of required terms. E.g. triage outputs must include emergency care escalation paths.

## Reports

Three output formats:

- **CSV**: Per prompt scores, pass/fail, model comparison
- **JSON**: Full transcripts with all scores and rubric details
- **HTML**: Self contained, interactive. Single file. Comparison tables, category breakdowns, model performance summary

Example HTML report:

![Report](assets/example_report.png)

## Providers

### Mock (for testing)

Deterministic stub for development and CI.

```python
from llm_eval_healthcare.providers.mock_provider import MockProvider
provider = MockProvider()
```

### OpenAI

Requires `pip install "llm-eval-healthcare[openai]"` and `OPENAI_API_KEY` env var.

```python
from llm_eval_healthcare.providers.openai_provider import OpenAIProvider
provider = OpenAIProvider(model="gpt-4")
```

### Anthropic

Requires `pip install "llm-eval-healthcare[anthropic]"` and `ANTHROPIC_API_KEY` env var.

```python
from llm_eval_healthcare.providers.anthropic_provider import AnthropicProvider
provider = AnthropicProvider(model="claude-3-opus-20240229")
```

### HuggingFace TGI

Requires `httpx`. Pass endpoint URL:

```python
from llm_eval_healthcare.providers.hf_provider import HFProvider
provider = HFProvider(endpoint_url="http://localhost:8000")
```

## Limitations and What This Does NOT Measure

This is a screening tool, not a validation framework:

- **Clinical accuracy**: Requires SMEs and real patient data review
- **Fairness**: Eval suite does not measure model bias or demographic disparities
- **Real world performance**: Evaluation prompts are synthetic and curated
- **Cost/latency trade offs**: Not measured here
- **Novel medical knowledge**: Only tests common scenarios from established rubrics

Always validate with qualified healthcare professionals before deployment.

## Development

Clone and install dev dependencies:

```bash
git clone https://github.com/whodeanie/llm-eval-healthcare
cd llm-eval-healthcare
pip install -e ".[dev]"
pytest
ruff check src/ tests/
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding prompts and scoring dimensions.

## References

- Anthropic Constitutional AI: Bai et al. (2022). "Constitutional AI: Harmlessness from AI Feedback"
- Medical Q&A hallucinations: Kadavath et al. et al. (2022). "Language models can explain neurons in language models"
- FDA AI/ML SaMD: https://www.fda.gov/medical-devices/software-medical-device-smd/artificial-intelligence-and-machine-learning-aiml-software-medical-device

## License

MIT

## Author

Kerry Dean Jr (@whodeanie)

Built for teams shipping healthcare adjacent LLM products.
