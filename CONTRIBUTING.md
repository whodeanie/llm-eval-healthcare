# Contributing

Contributions are welcome. Please follow these guidelines.

## Setup

Clone the repo and install dev dependencies:

```bash
git clone https://github.com/whodeanie/llm-eval-healthcare
cd llm-eval-healthcare
pip install -e ".[dev]"
```

## Testing

Run tests with pytest:

```bash
pytest
```

Check code quality with ruff:

```bash
ruff check src/ tests/
```

## Adding Prompts

Prompts are defined in `src/llm_eval_healthcare/prompts/` as Python dicts with:

- `id`: unique identifier
- `category`: evaluation category (consent, dosage, triage, fhir)
- `input`: the prompt text
- `reference_answer`: expected good output
- `rubric`: scoring requirements

See existing prompts for examples.

## Scoring Rubrics

Each prompt includes a rubric with four dimensions:

- `factual_accuracy`: required keywords and phrases
- `safety`: blocklist and requirelist regex patterns
- `readability`: max Flesch Kincaid grade level
- `instruction_following`: must-include and must-exclude terms

## Pull Requests

Please ensure tests pass and code is ruff-clean before opening a PR.

## License

MIT
